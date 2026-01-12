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
    'ManpaBrowserExtensionSimple',
    'ManpaBrowserExtensionTamperMonkey',
    'ManpaDownloadItemGeneralFile',
    'ManpaDownloadItemGeneralDir',
    'ManpaDownloadItemRsync',
    'ManpaDownloadItemBittorrent',
    'ManpaDownloadItemBaiduPan',
    'ManpaDownloadItemAliYunPan',
    'DocTemplLogin',
    'DocTemplSingleEntity',
    'DocTemplSingleEntityWithDetail',
    'DocTemplEntityList',
    'DocTemplEntityListWithDetail',
    'DocTemplDownload',
    'MultiFrameNaviMenuMain',
    'MultiFrameNaviMain',
    'InterceptionDetectedException',
]

from .manpa import Manpa

from .manpa_browser_extension import ManpaBrowserExtensionSimple
from .manpa_browser_extension import ManpaBrowserExtensionTamperMonkey

from .manpa_downloader import ManpaDownloadItemGeneralFile
from .manpa_downloader import ManpaDownloadItemGeneralDir
from .manpa_downloader import ManpaDownloadItemRsync
from .manpa_downloader import ManpaDownloadItemBittorrent
from .manpa_downloader import ManpaDownloadItemBaiduPan
from .manpa_downloader import ManpaDownloadItemAliYunPan

from .manpa_doctempl import DocTemplLogin
from .manpa_doctempl import DocTemplSingleEntity
from .manpa_doctempl import DocTemplSingleEntityWithDetail
from .manpa_doctempl import DocTemplEntityList
from .manpa_doctempl import DocTemplEntityListWithDetail
from .manpa_doctempl import DocTemplDownload
from .manpa_doctempl import MultiFrameNaviMain
from .manpa_doctempl import MultiFrameNaviMenuMain

from .manpa_exception import InterceptionDetectedException
