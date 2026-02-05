#!/usr/bin/python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

# Copyright (c) 2019-2020 Fpemud <fpemud@sina.com>
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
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

"""
manpa - crawl slowly

@author: Fpemud
@license: GPLv3 License
@contact: fpemud@sina.com
"""

__author__ = "fpemud@sina.com (Fpemud)"

__version__ = "0.0.1"

__all__ = [
    'Manpa',
    'BrowserExtensionSimple',
    'BrowserExtensionTamperMonkey',
    'BrowserExtensionAdGuardAdBlocker',
    'BrowserExtensionUBlock',
    'UserScriptLinkSwift',
    'UserScriptBaiduYunBatchTransfer',
    'DownloadItemGeneralFile',
    'DownloadItemGeneralDir',
    'DownloadItemRsync',
    'DownloadItemBittorrent',
    'DownloadItemBaiduPan',
    'DownloadItemAliYunPan',
    'DocTemplLogin',
    'DocTemplSingleEntity',
    'DocTemplSingleEntityWithDetail',
    'DocTemplEntityList',
    'DocTemplEntityListWithDetail',
    'DocTemplDownload',
    'MultiFrameNaviMenuMain',
    'MultiFrameNaviMain',
    'BrowserExtensionException',
    'InterceptionDetectedException',
]

from ._main import Manpa

from ._browser_extension import BrowserExtensionSimple
from ._browser_extension import BrowserExtensionTamperMonkey
from ._browser_extension import BrowserExtensionAdGuardAdBlocker
from ._browser_extension import BrowserExtensionUBlock

from ._user_script import UserScriptLinkSwift
from ._user_script import UserScriptBaiduYunBatchTransfer

from ._downloader import DownloadItemGeneralFile
from ._downloader import DownloadItemGeneralDir
from ._downloader import DownloadItemRsync
from ._downloader import DownloadItemBittorrent
from ._downloader import DownloadItemBaiduPan
from ._downloader import DownloadItemAliYunPan

from ._doctempl import DocTemplLogin
from ._doctempl import DocTemplSingleEntity
from ._doctempl import DocTemplSingleEntityWithDetail
from ._doctempl import DocTemplEntityList
from ._doctempl import DocTemplEntityListWithDetail
from ._doctempl import DocTemplDownload
from ._doctempl import MultiFrameNaviMain
from ._doctempl import MultiFrameNaviMenuMain

from ._exception import BrowserExtensionException
from ._exception import InterceptionDetectedException
