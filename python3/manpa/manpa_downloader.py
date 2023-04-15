#!/usr/bin/env python3
# -*- coding: utf-8; tab-width: 4; indent-tabs-mode: t -*-

# manpa_exception.py -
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


import os
import time
import random
import subprocess
from dataclasses import dataclass
from .manpa_util import ManpaUtil


class ManpaDownloader:

    def __init__(self, parent):
        self._parent = parent
        self._working = False

    def dispose(self):
        assert self._parent._downloader == self
        self._parent._downloader = None
        self._parent = None

    def download(self, download_item_list, progress_callback=None):
        pass


class ManpaDownloadItem:
    pass


class ManpaDownloadItemGeneralFile(ManpaDownloadItem):
    pass

# def __init__(self, **kwargs):
#     assert "url" in kwargs:
    
#     item_type, url, local_file_path=None, target_dir_path=None, local_file_name=None, using_temp_name=False):
#     assert item_type in [self.ITEM_TYPE_FILE, ITEM_TYPE_DIR]
#     assert url.startswith("http://") or url.startswith("https://") or url.startswith("ftp://")



class ManpaDownloadItemGeneralDir(ManpaDownloadItem):
    pass


class ManpaDownloadItemRsync(ManpaDownloadItem):
    pass


class ManpaDownloadItemBittorrent(ManpaDownloadItem):
    pass


class ManpaDownloadItemBaiduPan(ManpaDownloadItem):
    pass


class ManpaDownloadItemAliYunPan(ManpaDownloadItem):
    pass


@dataclass
class ManpaDownloadProgress:
    status: int







#     def download_file(self, url, filename=None, using_tmpfile=False, ):
#         assert url.startswith("http://") or url.startswith("https://") or url.startswith("ftp://")
#         if filename is None:
#             assert not using_tmpfile

#         if len(self._parent._proxyList) > 0:
#             envDict = {
#                 'http_proxy': self._parent._proxyList[0],
#                 'https_proxy': self._parent._proxyList[0],
#                 'ftp_proxy': self._parent._proxyList[0],
#             }
#             envDict.update(os.environ)
#         else:
#             envDict = None

#         targetFullfn = os.path.join(self._parent.downloadDir, filename)
#         if using_tmpfile:
#             downloadingFullfn = os.path.join(self._parent.downloadDir, ".downloading")
#         else:
#             downloadingFullfn = targetFullfn

#         ManpaUtil.forceDelete(downloadingFullfn)
#         ManpaUtil.forceDelete(targetFullfn)

#         i = 0
#         while True:
#             try:
#                 subprocess.check_call(["wget", "-c", "-U", user-agent, "--quiet", "-O", downloadingFullfn, url], env=envDict)
#                 break
#             except subprocess.CalledProcessError:
#                 progress_callback()
#                 time.sleep(random.randint(10, 60))
#                 i += 1

#         if using_tmpfile:
#             os.rename(downloadingFullfn, targetFullfn)


# class ManpaDownloadItem:

#     ITEM_TYPE_FILE = 0
#     ITEM_TYPE_DIR = 1

#     def __init__(self, item_type, url, local_file_path=None, target_dir_path=None, local_file_name=None, using_temp_name=False, progress_callback=None):
#         assert item_type in [self.ITEM_TYPE_FILE, ITEM_TYPE_DIR]
#         assert url.startswith("http://") or url.startswith("https://") or url.startswith("ftp://")

#         self._url = url

#     url: str
#     local_path: str
#     using_tmpfile: bool


