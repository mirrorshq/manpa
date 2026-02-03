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
import abc
import mrget
import pathlib
from ._util import ManpaUtil


class UserScriptBase(abc.ABC):

    def __init__(self):
        self._parent = None
        self._id = None
        self._mainFilename = None
        self._cacheDir = None

    @property
    def id(self):
        return self._id

    @property
    def main_filename(self):
        return self._mainFilename

    @property
    def main_filepath(self):
        return os.path.join(self._cacheDir, self._mainFilename)

    def _init(self, parent, id, main_filename):
        self._parent = parent
        self._id = id
        self._mainFilename = main_filename
        self._cacheDir = os.path.join(self._parent._cacheUserScriptDir, self._id)

    @abc.abstractmethod
    def _prepare(self):
        # prepare before running browser
        pass


class UserScriptLinkSwift(UserScriptBase):

    @property
    def homepages(self):
        return [
            "https://openuserjs.org/scripts/hmjz100/LinkSwift",
            "https://scriptcat.org/zh-CN/script-show-page/1604",
        ]

    def _init(self, parent):
        super()._init(parent, "linkswift", "（改）网盘直链下载助手.user.js")

    def _prepare(self):
        url = "https://gitee.com/hmjz100/LinkSwift"
        ManpaUtil.gitPull(self._cacheDir, reclone_on_failure=True, clone_url=url, quiet=True)

        fullfn = os.path.join(self._cacheDir, self._mainFilename)
        buf = pathlib.Path(fullfn).read_text()
        if True:
            # remove auto show update dialog, this line is in init() function
            assert "await base.showUpdate();" in buf
            buf = buf.replace("await base.showUpdate();", "")
        if True:
            # remove init dialog, do its work but eliminate the dialog
            lineList = buf.split("\n")
            iStart = 0
            for i in range(len(lineList)):
                line = lineList[i]
                if iStart == 0:
                    if "async showInitDialog() {" in line:
                        iStart = 10
                elif iStart == 10:
                    if "if (dialog.isDenied) {" in line:
                        lineList[i] = line.replace("dialog.isDenied", "true")
                        iStart = 20
                    else:
                        lineList[i] = ""
                elif iStart == 20:
                    if 'let list = base.getValue("setting_init");' in line:
                        iStart = 30
                    else:
                        lineList[i] = ""
                elif iStart == 30:
                    if "message.success" in line:
                        lineList[i] = ""
                    elif "await base.sleep(1500);" in line:
                        lineList[i] = ""
                    elif "location.reload();" in line:
                        lineList.insert(i + 1, ("\t" * line.count("\t")) + "return;")
                        iStart = 40
                        break
            assert iStart == 40
            buf = "\n".join(lineList) + "\n"
        if False:
            # auto call showInitDialog(), so that its work is done silently
            lineList = buf.split("\n")
            bFound = False
            for i in range(len(lineList)):
                line = lineList[i]
                if "main.init();" in line:
                    lineList.insert(i + 1, ("\t" * line.count("\t")) + "base.showInitDialog();")
                    bFound = True
                    break
            assert bFound
            buf = "\n".join(lineList) + "\n"
        pathlib.Path(fullfn).write_text(buf)


class UserScriptBaiduYun(UserScriptBase):

    def __init__(self, strip=False):
        super().__init__()
        self._bStrip = strip

    def _init(self, parent):
        if not self._bStrip:
            super()._init(parent, "baiduyun", "baiduyun.user.js")
        else:
            super()._init(parent, "baiduyun-stripped", "baiduyun.user.js")

    def _prepare(self):
        url = mrget.target_urls("mirror://github/yutaoxie/baiduyun")[0]
        ManpaUtil.gitPull(self._cacheDir, reclone_on_failure=True, clone_url=url, quiet=True)

        if self._bStrip:
            fullfn = os.path.join(self._cacheDir, self._mainFilename)
            buf = pathlib.Path(fullfn).read_text()
            if True:
                # this function behaves abnormally, and, in fact, we don't need it, we always pulls the latest code
                buf = buf.replace("checkUpdate();", "loadPanhelper();")
            pathlib.Path(fullfn).write_text(buf)


# seems only useable for quark
# https://greasyfork.org/zh-CN/scripts/512125-网盘直链下载助手-自动显示暗号
# https://github.com/syhyz1990/baiduyun
# panlinker.user.js


# https://greasyfork.org/zh-CN/scripts/537189-全网vip视频免费破解去广告-最新
# https://github.com/88lin/video_vip

# https://greasyfork.org/zh-CN/scripts/549231-解除网站不允许复制的限制-专治流氓
# https://github.com/Picasso-TX/TKScript
