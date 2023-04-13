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


class ManpaWgetDownloader:

    def __init__(self, parent):
        self._parent = parent

    def download(self, url, filename=None, using_tmpfile=False, progress_callback=None, complete_callback=None):
        assert url.startswith("http://") or url.startswith("https://") or url.startswith("ftp://")
        if filename is None:
            assert not using_tmpfile

        if len(self._parent._proxyList) > 0:
            envDict = {
                'http_proxy': self._parent._proxyList[0],
                'https_proxy': self._parent._proxyList[0],
                'ftp_proxy': self._parent._proxyList[0],
            }
            envDict.update(os.environ)
        else:
            envDict = None

        downloadingFullfn = 


        i = 0
        while True:
            try:
                if filename is not None:
                    if using_tmpfile:
                        tmpfullfn = os.path.join(self._parent.downloadDir, ".downloading")
                        subprocess.check_call(["wget", "-c", "--quiet", "-O", tmpfullfn, url], env=envDict)
                        os.rename(tmpfullfn, os.path.join(self._parent.downloadDir, filename))
                    else:
                        subprocess.check_call(["wget", "-c", "--quiet", "-O", os.path.join(self._parent.downloadDir, filename), url], env=envDict)
                else:
                    subprocess.check_call(["wget", "-c", "--quiet", "-P", self._parent.downloadDir, url], env=envDict)
                break
            except subprocess.CalledProcessError:
                progress_callback()
                i += 1
                time.sleep(random.randint(10, 60))


class ManpaWgetDownloaderProgress:
    pass