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


import io
import cv2
import PIL.Image
import time
import numpy
import threading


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


class SeleniumRecordThread(threading.Thread):

    def __init__(self, driver, videoLogFile):
        super().__init__()
        self._driver = driver
        self._videoLogFile = videoLogFile
        self._fps = 30
        self._bStop = False

    def run(self):
        out = None
        if True:
            firstFrame = self._captureFrame()

            height, width, _ = firstFrame.shape
            frameSize = (width, height)

            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(self._videoLogFile, fourcc, self._fps, frameSize)

            out.write(firstFrame)
            del firstFrame              # release memory

        while not self._bStop:
            startTime = time.time()

            frame = self._captureFrame()
            out.write(frame)

            elapsed = time.time() - startTime
            if elapsed < 1 / self._fps:
                time.sleep(1 / self._fps - elapsed)

        out.release()

    def stop(self):
        assert not self._bStop
        self._bStop = True
        self.join()

    def _captureFrame(self):
        screenshot = self._driver.get_screenshot_as_png()
        img = PIL.Image.open(io.BytesIO(screenshot))
        return cv2.cvtColor(numpy.array(img), cv2.COLOR_RGBA2RGB)


class InternalWebDriverRecoverableError(Exception):
    pass


class InternalWebDriverOtherError(Exception):
    pass
