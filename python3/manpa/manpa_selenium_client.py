#!/usr/bin/env python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

# manpa_selenium_client.py -
#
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


import time
import selenium
import selenium.webdriver
from selenium.webdriver.common.by import By
from .manpa_util import ManpaUtil, SeleniumUtil
from .manpa_exception import InterceptionDetectedException


class ManpaSeleniumWebDriver:

    def __init__(self, parent):
        self._parent = parent
        self._parent._seleniumClientList.append(self)

        self._driver = None
        try:
            # select User-Agent
            ua = ManpaUtil.getRandomUserAgent()

            # select chromium options
            options = []
            if True:
                options = selenium.webdriver.chrome.options.Options()
                options.add_argument('--no-sandbox')                    # FIXME
                options.add_argument('--ignore-ssl-error=yes')
                options.add_argument('--ignore-certificate-errors')     # FIXME
                options.add_argument('--disable-popup-blocking')
                options.add_argument('--no-default-browser-check')
                options.add_argument('--ozone-platform=x11')            # FIXME: to use xvfb
                if ua is not None:
                    options.add_argument('--user-agent=' + ua)
                if len(self._parent._proxyList) > 0:
                    options.add_argument('--proxy-server=' + self._parent._proxyList[0])        # FIXME: get random proxy

            # select chromium preferences
            prefs = dict()
            if True:
                # enable download capabilities
                prefs.update({
                    "download.default_directory": self._parent._tmpDir,
                    "download.prompt_for_download": False,
                    "download.directory_upgrade": True,
                    "safebrowsing.enabled": False,
                    "safebrowsing.disable_download_protection": True,
                })

            # create webdriver object
            options.add_experimental_option("prefs", prefs)
            self._driver = selenium.webdriver.Chrome(options=options)
        except Exception:
            self.dispose()
            raise

    def dispose(self):
        if self._driver is not None:
            self._driver.quit()
            self._driver = None
        if True:
            self._parent._seleniumClientList.remove(self)
            self._parent = None

    def get_current_url(self):
        return self._driver.current_url

    def load(self, url):
        # load page
        while True:
            try:
                self._driver.get(url)
                ManpaUtil.waitRandomTime()
                break
            except selenium.common.exceptions.TimeoutException:
                pass
            except selenium.common.exceptions.WebDriverException as e:
                while True:
                    if len(self._parent._proxyList) > 0:
                        if "net::ERR_PROXY_CONNECTION_FAILED" in e.msg:
                            break                                           # unknown error: net::ERR_PROXY_CONNECTION_FAILED
                        if "net::ERR_TUNNEL_CONNECTION_FAILED" in e.msg:
                            break                                           # unknown error: net::ERR_TUNNEL_CONNECTION_FAILED
                    raise
            ManpaUtil.waitRandomTime()

        # dismiss mask
        driver = self._driver
        win_width = driver.execute_script('return document.documentElement.clientWidth')
        win_height = driver.execute_script('return document.documentElement.clientHeight')
        print("debug1, %d, %d" % (win_width, win_height))
        # tlist = self._driver.find_elements(by=By.XPATH, value="//body/descendant-or-self::*[contains(@style, 'z-index')]")
        tlist = self._driver.find_elements(by=By.XPATH, value="//body/descendant-or-self::*[not(@hidden)]")
        # tlist = driver.execute_script("""
        #     return Array.from(arguments[0]).sort((a, b) => {
        #         const aZIndex = parseInt(window.getComputedStyle(a).getPropertyValue('z-index'));
        #         const bZIndex = parseInt(window.getComputedStyle(b).getPropertyValue('z-index'));
        #         return aZIndex - bZIndex;
        #     });
        # """, tlist)
        for e in tlist:
            elem = e
            elem_left_bound = elem.location.get('x')
            elem_top_bound = elem.location.get('y')
            elem_width = elem.size.get('width')
            elem_height = elem.size.get('height')
            print(f"debug2 {e.tag_name}, {elem_left_bound}, {elem_top_bound}, {elem_width}, {elem_height}")
            if elem_left_bound == 0 and elem_top_bound == 0 and elem_width >= win_width and elem_height >= win_height:
                if e.tag_name != "body":
                    if e.value_of_css_property('z-index') != "auto":
                        print(f"found {e.tag_name}, {elem_left_bound}, {elem_top_bound}, {elem_width}, {elem_height}, {e.value_of_css_property('z-index')}")

        assert False



        # dismiss mask
        while True:
            maskElem = SeleniumUtil.findMaskElement(self._driver)
            if maskElem is None:
                print("mask found %s, %d" % (maskElem.tag_name, maskElem.value_of_css_property("z-index")))
                ManpaUtil.waitRandomTime()
                break
            SeleniumUtil.removeElement(self._driver, maskElem)

        # dismiss floating dialogs
        if True:
            # FIXME: dynamicwallpaper.club
            tags = self._driver.find_elements(by=By.XPATH, value=".//seciont[@class='cookieControl']")
            if len(tags) > 0:
                print("cookie dialog found")
                ManpaUtil.waitRandomTime()
                assert len(tags) == 1
                SeleniumUtil.removeElement(self._driver, tags[0])

    def click(self, elem):
        try:
            if not SeleniumUtil.isElementCompletelyInViewport(self._driver, elem):
                SeleniumUtil.moveElementToCenterOfViewPort(self._driver, elem)
                ManpaUtil.waitRandomTime()
            elem.click()
            ManpaUtil.waitRandomTime()
        except selenium.common.exceptions.ElementClickInterceptedException:
            self._parent._intercepted = True
            raise InterceptionDetectedException()

    # deprecated
    def get_and_wait(self, url):
        self.load(url)

    # deprecated
    def click_and_wait(self, elem):
        self.click(elem)

    def retrieve_download_information_and_remove_download(self):
        # return (url, filename)
        # webdriver.find_element is not valid here because download page uses shadow DOM

        downloadManagerSelector = "document.querySelector('downloads-manager')"
        downloadFileSelector = "%s.shadowRoot.querySelector('#downloadsList downloads-item')" % (downloadManagerSelector)

        # open new tab as download manager
        self.execute_script("window.open()")
        self.switch_to.window(self.window_handles[-1])
        self.get("chromium://downloads/")
        while self.execute_script("return %s" % (downloadManagerSelector)) is None:
            time.sleep(1)
        while self.execute_script("return %s" % (downloadFileSelector)) is None:
            time.sleep(1)

        # get information
        url = self.execute_script("return %s.shadowRoot.querySelector('div#content  #file-link').href" % (downloadFileSelector))
        filename = self.execute_script("return %s.shadowRoot.querySelector('div#content  #file-link').text" % (downloadFileSelector))

        # cancel download, delete download item, close tab
        self.execute_script("%s.shadowRoot.querySelector('cr-button[focus-type=\"cancel\"]').click()" % (downloadFileSelector))
        time.sleep(1)
        self.execute_script("%s.shadowRoot.querySelector('cr-icon-button[id=\"remove\"]').click()" % (downloadFileSelector))
        time.sleep(1)
        self.close()

        # return result
        return (url, filename)

    def wait_download_complete_and_retrieve_downloaded_file(self):
        assert False

    def mark_identified_element(self, element, message=None):
        # FIXME
        return

    def mark_identified_elements(self, elements, message=None):
        # FIXME
        return

    def mark_error_element(self, element, message=None):
        # FIXME
        return

    def mark_error_elements(self, elements, message=None):
        # FIXME
        return

    def __getattr__(self, attr):
        return getattr(self._driver, attr)

    def __enter__(self):
        return self

    def __exit__(self, type, value, traceback):
        self.dispose()


class ManpaSeleniumWebElement:

    def __init__(self, elem):
        self._elem = elem

    def mark_identified(self, message=None):
        # FIXME
        return

    def mark_error(self, message=None):
        # FIXME
        return

    def __getattr__(self, attr):
        return getattr(self._elem, attr)
