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
import sys
import time
import glob
import http
import mrget
import shutil
import pygit2
import random
import socket
import urllib.error
import urllib.request
import pathlib
import tenacity
import selenium
import functools
import subprocess
import fake_useragent


class SeleniumUtil:

    # FIXME: not usable
    @staticmethod
    def findMaskElement(driver):
        elements = driver.find_elements(selenium.webdriver.common.by.By.CSS_SELECTOR, "[style*='z-index']")
        if len(elements) > 0:
            max_z_index = max([int(e.value_of_css_property("z-index")) for e in elements])
            max_z_index_element = driver.find_element(selenium.webdriver.common.by.By.CSS_SELECTOR, "[style*='z-index:%d']" % (max_z_index))
            if SeleniumUtil.elementIsMask(max_z_index_element):
                return max_z_index_element
        return None

    # FIXME: not usable
    @staticmethod
    def elementIsMask(driver, elem):
        elem_left_bound = elem.location.get('x')
        elem_top_bound = elem.location.get('y')
        elem_width = elem.size.get('width')
        elem_height = elem.size.get('height')

        win_width = driver.execute_script('return document.documentElement.clientWidth')
        win_height = driver.execute_script('return document.documentElement.clientHeight')

        return all((0 == elem_left_bound,
                    win_width == elem_width,
                    0 == elem_top_bound,
                    win_height == elem_height))

    @staticmethod
    def isElementCompletelyInViewport(driver, elem):
        elem_left_bound = elem.location.get('x')
        elem_top_bound = elem.location.get('y')
        elem_width = elem.size.get('width')
        elem_height = elem.size.get('height')
        elem_right_bound = elem_left_bound + elem_width
        elem_lower_bound = elem_top_bound + elem_height

        win_upper_bound = driver.execute_script('return window.pageYOffset')
        win_left_bound = driver.execute_script('return window.pageXOffset')
        win_width = driver.execute_script('return document.documentElement.clientWidth')
        win_height = driver.execute_script('return document.documentElement.clientHeight')
        win_right_bound = win_left_bound + win_width
        win_lower_bound = win_upper_bound + win_height

        return all((win_left_bound <= elem_left_bound,
                    win_right_bound >= elem_right_bound,
                    win_upper_bound <= elem_top_bound,
                    win_lower_bound >= elem_lower_bound))

    @staticmethod
    def moveElementToCenterOfViewPort(driver, elem):
        driver.execute_script('arguments[0].scrollIntoView({block: "center", inline: "center"})', elem)

    @staticmethod
    def removeElement(driver, elem):
        driver.execute_script('arguments[0].remove()', elem)


class ManpaUtil:

    @staticmethod
    def copyStream(f, f2):
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            f2.write(chunk)

    @classmethod
    def robustUrlOpen(cls, *kargs, **kwargs):
        assert "timeout" not in kwargs

        timeoutSeconds = 60
        tryCount, retryWaitSeconds = cls._parseWgetrc()

        def _retryIfTrue(e):
            if isinstance(e, http.client.RemoteDisconnected):
                return True
            if isinstance(e, http.client.IncompleteRead):
                return True
            if isinstance(e, urllib.error.URLError):
                if isinstance(e.reason, socket.gaierror):
                    return True
                if isinstance(e.reason, TimeoutError):
                    return True
            if isinstance(e, TimeoutError):
                return True
            if isinstance(e, ConnectionResetError):
                return True
            return False

        if tryCount == 0:
            retryer = tenacity.Retrying(wait=tenacity.wait_fixed(retryWaitSeconds),
                                        retry=tenacity.retry_if_exception(_retryIfTrue),
                                        reraise=True)
        else:
            retryer = tenacity.Retrying(wait=tenacity.wait_fixed(retryWaitSeconds),
                                        stop=tenacity.stop_after_attempt(tryCount),
                                        retry=tenacity.retry_if_exception(_retryIfTrue),
                                        reraise=True)

        def getResp():
            return urllib.request.urlopen(*kargs, **kwargs, timeout=timeoutSeconds)

        for attempt in retryer:
            yield attempt, getResp

    @functools.cache
    @staticmethod
    def _parseWgetrc():
        tryCount = 20
        waitRetry = 10

        try:
            buf = pathlib.Path("/etc/wgetrc").read_text()
            # tryCount
            m = re.search(r"^\s*tries\s*=\s*([0-9]+)\s*$", buf, re.M)
            if m is not None:
                tryCount = int(m.group(1))
            # waitRetry
            m = re.search(r"^\s*waitretry\s*=\s*([0-9]+)\s*$", buf, re.M)
            if m is not None:
                waitRetry = int(m.group(2))
        except FileNotFoundError:
            pass

        return (tryCount, waitRetry)

    @staticmethod
    def sleepyZeroToMax(start, waitType):
        i = start
        while True:
            yield i
            if i >= sys.maxsize:
                raise ValueError("value too large")
            time.sleep(ManpaUtil.getRandomWaitTime(waitType))
            i += 1

    @staticmethod
    def forceDelete(path):
        if os.path.islink(path):
            os.remove(path)
        elif os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        elif os.path.lexists(path):
            os.remove(path)             # other type of file, such as device node
        else:
            pass                        # path does not exist, do nothing

    @staticmethod
    def removeDirContentExclude(dirPath, excludeList):
        for fn in os.listdir(dirPath):
            if fn not in excludeList:
                ManpaUtil.forceDelete(os.path.join(dirPath, fn))

    @staticmethod
    def getRandomUserAgent():
        return fake_useragent.UserAgent(platforms='desktop').random

    @staticmethod
    def getRandomWaitTime(waitType):
        if waitType == "1":
            return 1
        elif waitType == "short":
            return random.randrange(1, 5)
        elif waitType == "middle":
            return random.randrange(5, 10)
        elif waitType == "long":
            return random.randrange(10, 30)
        else:
            assert False

    @staticmethod
    def getMaxWaitTime(waitType):
        if waitType == "1":
            return 1
        elif waitType == "short":
            return 5
        elif waitType == "middle":
            return 10
        elif waitType == "long":
            return 30
        elif waitType == "forever":
            # selenium sucks that it has no wait-forever option
            # so we provide one day as the wait time, caller must also use a "while True"
            return 60 * 60 * 24
        else:
            assert False

    @staticmethod
    def createVideoRecordProcess(width, height, colordepth, displayNumber, outputFile):
        cmd = [
            "/usr/bin/ffmpeg",
            "-f",
            "x11grab",
            "-s",
            "%dx%d" % (width, height),
            "-r",
            "%d" % (colordepth),
            "-i",
            ":%d+nomouse" % (displayNumber),
            "-c:v",
            "libx264",
            "-preset",
            "superfast",
            "-pix_fmt",
            "yuv420p",
            "-s",
            "%dx%d" % (width, height),
            "-threads",
            "0",
            "-f",
            "flv",
            outputFile,
        ]
        return subprocess.Popen(cmd)

    @staticmethod
    def gitHasCommitOrTag(path, commit_or_tag):
        repo = pygit2.Repository(path)
        if commit_or_tag.startswith("refs/tags/"):        # tag
            try:
                repo.revparse_single(commit_or_tag)
                return True
            except KeyError:
                return False
        else:                                             # commit hash
            try:
                repo[commit_or_tag]
                return True
            except KeyError:
                return False

    @staticmethod
    def gitConfigGet(dirName, name):
        # FIXME: should change to use libgit2
        gitDir = os.path.join(dirName, ".git")
        cmdStr = "GIT_PAGER=cat git --git-dir=\"%s\" --work-tree=\"%s\" config --get-all %s" % (gitDir, dirName, name)
        ret = subprocess.check_output(cmdStr, shell=True, text=True).rstrip("\n")

        if name in ["remote.origin.fetch"]:
            return ret.split("\n")

        assert "\n" not in ret
        return ret

    @classmethod
    def gitConfigCompare(cls, dirName, name, value):
        if name == "remote.origin.fetch":
            if not isinstance(value, list):
                value = [value]

            tlist = cls.gitConfigGet(dirName, name)
            for item in value:
                idx = tlist.index(item)
                if idx < 0:
                    return False
                tlist.pop(idx)

            if len(tlist) == 0:
                return True
            elif len(tlist) == 1:
                # it is the default value git auto adds
                # yes it is for repositories that has only one remote, and we only use this kind of repositories
                return tlist[0] == "+refs/heads/*:refs/remotes/origin/*"
            else:
                return False

        if name == "remote.origin.url":
            if not isinstance(value, list):
                value = [value]
            return cls.gitConfigGet(dirName, name) in value

        return cls.gitConfigGet(dirName, name) == value

    @classmethod
    def gitClean(cls, dest_directory):
        for fullfn in glob.glob(os.path.join(dest_directory, ".git", "**", "*.lock"), recursive=True):
            # FIXME:
            # should detect if this lock file is currently occupied by a git process?
            # git simply creates a plain file, or creates a real lock file?
            cls.forceDelete(fullfn)
        subprocess.check_call(["/usr/bin/git", "-C", dest_directory, "reset", "--hard", "--quiet"])  # revert any modifications
        subprocess.check_call(["/usr/bin/git", "-C", dest_directory, "clean", "-xfd"])               # delete untracked files

    @classmethod
    def gitPull(cls, dest_directory, reclone_on_failure=False, clone_url=None, clone_config=None, quiet=False):
        recoverableError = {
            "fatal: unknown index entry format": "match",
            "fatal: refusing to merge unrelated histories": "match",
            "fatal: Updating an unborn branch with changes added to the index.": "match",
            "error: .* did not send all necessary objects": "regex-match",
            "fatal: .* is corrupt": "regex-match",
        }

        if reclone_on_failure:
            if clone_url.startswith("mirror://"):
                mrList = mrget.target_urls(clone_url)
                clone_url = mrList[0]
            else:
                mrList = [clone_url]
        else:
            assert clone_url is None

        if quiet:
            quietArg = "-q"
        elif sys.stderr.isatty():
            quietArg = "--progress"    # Util.shellExec() use pipe to do advanced process, we add "--progress" so that progress can still be displayed
        else:
            quietArg = ""

        mode = "pull"
        while reclone_on_failure:
            if not os.path.exists(dest_directory):
                mode = "clone"
                break
            if not os.path.isdir(os.path.join(dest_directory, ".git")):
                mode = "clone"
                break
            if not cls.gitConfigCompare(dest_directory, "remote.origin.url", mrList):
                mode = "clone"
                break
            if clone_config is not None:
                for k, v in clone_config.items():
                    if not cls.gitConfigCompare(dest_directory, k, v):
                        mode = "clone"
                        break
            break

        while True:
            if mode == "pull":
                try:
                    cls.gitClean(dest_directory)
                except BaseException:
                    if not reclone_on_failure:
                        raise
                    mode = "clone"
                    continue

                try:
                    cmdList = [
                        "git",
                        "-C",
                        dest_directory,
                        "pull",
                        "--rebase",
                        "--no-stat",
                    ]
                    if quietArg != "":
                        cmdList.append(quietArg)
                    subprocess.check_call(cmdList)
                    break
                except subprocess.CalledProcessError as e:
                    bFound = False
                    for recoverableErrorStr, ret in recoverableError.items():
                        if ret == "match":
                            if recoverableErrorStr in str(e.stdout):
                                bFound = True
                                break
                        elif ret == "regex-match":
                            if re.search(recoverableErrorStr, str(e.stdout), re.M):
                                if not reclone_on_failure:
                                    bFound = True
                                    break
                        else:
                            assert False
                    if bFound:
                        if not reclone_on_failure:
                            raise
                        mode = "clone"
                    continue

            if mode == "clone":
                cls.forceDelete(dest_directory)
                if clone_config is not None:
                    configArg = "--config %s" % (" ".join(['%s="%s"' % (k, v) for k, v in clone_config.items()]))       # FIXME: is it space separated?
                else:
                    configArg = ""
                cmd = "git clone %s %s \"%s\" \"%s\"" % (quietArg, configArg, clone_url, dest_directory)
                subprocess.check_call(cmd, shell=True)
                mode = "pull"                            # sometimes we may clone a bad repository which is not pullable, we pull after clone to make sure it is pullable
                continue

            assert False
