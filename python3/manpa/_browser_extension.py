#!/usr/bin/env python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

# Copyright (c) 2019-2020 Fpemud <fpemud@sina.com>
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated DocTemplation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.


import os
import re
import json
import time
import lxml.html
import mrget
import urllib.request
import pathlib
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from ._util import ManpaUtil
from ._exception import BrowserExtensionException
from ._user_script import UserScriptBase


class BrowserExtensionBase:

    def __init__(self):
        self._parent = None
        self._browser = None
        self._id = None
        self._allowUserScripts = None
        self._skipHomepageUrlPattern = None

    @property
    def browser(self):
        assert self._browser is not None
        return self._browser

    @property
    def id(self):
        assert self._id is not None
        return self._id

    @property
    def info_filename(self):
        assert self._id is not None
        return self._id + ".json"

    @property
    def data_filename(self):
        assert self._browser is not None and self._id is not None
        if self._browser == "chromium":
            return self._id + ".crx"
        elif self._browser == "firefox":
            return self._id + ".xpi"
        else:
            assert False

    def _init(self, parent, browser, id, allow_user_scripts, skip_homepage_url_pattern):
        # initialize object

        self._parent = parent
        self._browser = browser
        self._id = id
        self._allowUserScripts = bool(allow_user_scripts)
        self._skipHomepageUrlPattern = skip_homepage_url_pattern

    def _prepare(self):
        # prepare before running browser

        if self._browser == "chromium":
            # fetch info from chrome web store
            fullfn = os.path.join(self._parent._cacheExtensionDir, self.info_filename)
            req = urllib.request.Request(                                                               # it sucks that some chromewebstore mirror (e.g. https://chromewebstore.xi-xu.me) only accepts limited user-agent
                    mrget.target_urls("mirror://chromewebstore/detail/%s" % (self._id))[0],
                    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"})
            ver = None
            for attempt, getResp in ManpaUtil.robustUrlOpen(req):
                with attempt:
                    with getResp() as resp:
                        tlist = lxml.html.parse(resp).xpath(".//div")
                        for i, elem in enumerate(tlist):
                            if elem.text == "Version":
                                ver = tlist[i + 1].text
                                break
                        if ver is None:
                            raise BrowserExtensionException("cannot find version for %s extension")

            # construct info structure
            data = {
                "version": ver,
            }
            dataStr = json.dumps(data, indent=4)

            # compare and save info file
            bChanged = False
            try:
                if dataStr != pathlib.Path(fullfn).read_text():
                    pathlib.Path(fullfn).write_text(dataStr)
                    bChanged = True
            except FileNotFoundError:
                pathlib.Path(fullfn).write_text(dataStr)
                bChanged = True

            # download crx file if neccessary
            if bChanged:
                fullfn = os.path.join(self._parent._cacheExtensionDir, self.data_filename)
                req = urllib.request.Request(                                                           # it sucks that some chromewebstore mirror (e.g. https://chromewebstore.xi-xu.me) only accepts limited user-agent
                        mrget.target_urls("mirror://chromewebstore/crx/%s" % (self._id))[0],
                        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"})
                for attempt, getResp in ManpaUtil.robustUrlOpen(req):
                    with attempt:
                        with getResp() as resp:
                            with open(fullfn, "wb") as f:
                                ManpaUtil.copyStream(resp, f)

            return

        if self._browser == "firefox":
            assert False

        assert False

    def _configure(self, driver):
        if self._allowUserScripts:
            driver.get("chrome://extensions/?id=%s" % (self._id))

            WebDriverWait(driver, 1000).until(
                EC.presence_of_element_located((By.TAG_NAME, "extensions-toggle-row"))
            )
            for row in driver.find_elements((By.TAG_NAME, "extensions-toggle-row")):
                assert row.get_attribute('id') == "allow-user-scripts"
                row.click()
                break

            print("aaa")
            time.sleep(100)

            # reset
            driver.get("about:blank")


class BrowserExtensionSimple(BrowserExtensionBase):

    def __init__(self, id_dict):
        super().__init__()
        self._idict = id_dict

    def _init(self, parent, browser):
        super()._init(parent, browser, self._idict[browser], False, None)


class BrowserExtensionTamperMonkey(BrowserExtensionBase):

    def __init__(self, user_scripts=[]):
        assert all(isinstance(x, UserScriptBase) for x in user_scripts)
        super().__init__()
        self._userScriptList = user_scripts

    def _init(self, parent, browser):
        if browser == "chromium":
            super()._init(parent, browser, "gcalenpjmijncebpfijmoaglllgpjagf", True, r"https://www\.tampermonkey\.net/.*")
        elif browser == "firefox":
            assert False
        else:
            assert False

        # also initialize user script objects
        for u in self._userScriptList:
            u._init(parent)

    def _prepare(self):
        super()._prepare()
        for u in self._userScriptList:
            u._prepare()

    def _configure(self, driver):
        assert len(self._userScriptList) <= 1

        super()._configure(driver)

        if len(self._userScriptList) == 0:
            return

        # open tampermonkey extension user script config page
        driver.get("chrome-extension://%s/options.html#nav=new-user-script+editor" % (self._id))

        # tampermonkey extension auto opens its homepage in a new tab, it's annoying, close it after it appears
        curHandle = driver.current_window_handle
        while True:
            time.sleep(1)
            if len(driver.window_handles) > 1:
                driver.switch_to.window(driver.window_handles[-1])
                driver.close()
                break
        driver.switch_to.window(curHandle)

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".CodeMirror"))
        )
        for obj in self._userScriptList:
            driver.execute_script("""
                var editor = document.querySelector('.CodeMirror').CodeMirror;
                editor.setValue(arguments[0]);
                editor.refresh();
            """, pathlib.Path(obj.main_filepath).read_text())

            time.sleep(1)

            # save the script
            actions = ActionChains(driver)
            actions.key_down(Keys.CONTROL).send_keys('s').key_up(Keys.CONTROL).perform()

        # reset
        driver.get("about:blank")
