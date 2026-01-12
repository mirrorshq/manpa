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


class ManpaBrowserExtensionBase:
    
    def __init__(self):
        self._browser = None
        self._id = None
        self._fn = None

    @property
    def browser(self):
        assert self._browser is not None
        return self._browser

    @property
    def id(self):
        assert self._id is not None
        return self._id

    @property
    def filename(self):
        assert self._fn is not None
        return self._fn

    def _init(self, browser, id, filename=None):
        # initialize object

        self._browser = browser
        self._id = id
        if self._browser == "chromium":
            assert filename is None
            self._fn = id + ".crx"
        elif self._browser == "firefox":
            assert False
        else:
            assert False

    def _prepare(self):
        # prepare before running browser
        pass

    def _install(self):
        # install extension
        pass

    def _configure(self):
        # configure extension
        pass


class ManpaBrowserExtensionSimple(ManpaBrowserExtensionBase):

    def __init__(self, id_dict):
        self._id_dict = id_dict

    def _init(self, browser):
        super()._init(browser, self._id_dict[browser])


class ManpaBrowserExtensionTamperMonkey(ManpaBrowserExtensionBase):

    def _init(self, browser):
        if browser == "chromium":
            super()._init(browser, "gcalenpjmijncebpfijmoaglllgpjagf")
        elif browser == "firefox":
            assert False
        else:
            assert False
