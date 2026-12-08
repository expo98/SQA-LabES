#  This file was automatically generated using Pynguin.

import random as _pynguin_random
import pytest
import weakref as _pynguin_weakref

_pynguin_orig_seed = getattr(
    _pynguin_random.Random.seed, "__pynguin_orig__", _pynguin_random.Random.seed
)
_pynguin_tracked = _pynguin_weakref.WeakSet()


def _pynguin_deterministic_seed(self, x=None):
    if x is None:
        x = 42
    elif type(x).__hash__ is object.__hash__:
        x = f"{type(x).__module__}.{type(x).__name__}"
    _pynguin_orig_seed(self, x)
    _pynguin_tracked.add(self)


_pynguin_deterministic_seed.__pynguin_patched__ = True
_pynguin_deterministic_seed.__pynguin_orig__ = _pynguin_orig_seed
_pynguin_deterministic_seed.__pynguin_instances__ = _pynguin_tracked
_pynguin_random.Random.seed = _pynguin_deterministic_seed
import sys
import httpie.downloads

downloads_ = sys.modules["httpie.downloads"]


@pytest.fixture(scope="module", autouse=True)
def _pynguin_restore_random():
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


@pytest.fixture(autouse=True)
def _pynguin_seed_random():
    _pynguin_random.Random.seed = _pynguin_deterministic_seed
    _pynguin_random.seed(42)
    _pynguin_instances = getattr(
        _pynguin_random.Random.seed, "__pynguin_instances__", None
    )
    if _pynguin_instances is not None:
        for _inst in list(_pynguin_instances):
            _inst.seed(42)
    yield
    _pynguin_random.Random.seed = _pynguin_orig_seed


def test_0():
    var_4 = downloads_.get_unique_filename(filename="--body")
    assert var_4 == "--body"
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"


def test_1():
    var_8 = downloads_.Downloader()
    assert var_8.finished is False
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"


def test_2():
    with pytest.raises(OSError):
        downloads_.get_filename_max_length(directory=-137)


def test_3():
    var_4 = downloads_.get_unique_filename(filename="--body")
    assert var_4 == "--body"
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"
    var_36 = downloads_.filename_from_url(url=var_4, content_type=var_4)
    assert var_36 == "--body"


@pytest.mark.xfail(strict=True)
def test_4():
    var_80 = complex
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"
    downloads_.get_filename_max_length(directory=var_80)


def test_5():
    downloads_.trim_filename(filename=[], max_len=True)
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"


@pytest.mark.xfail(strict=True)
def test_6():
    var_10 = downloads_.filename_from_url(url="s<pS73ZB%dp", content_type={})
    assert var_10 == "s<pS73ZB%dp"
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"
    var_77 = downloads_.Downloader()
    assert var_77.finished is False
    var_77.pre_request(request_headers=1)


def test_7():
    var_10 = downloads_.trim_filename(filename='QR{B"]4GD^Yc-', max_len=True)
    assert var_10 == "Q"
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"


def test_8():
    var_4 = downloads_.get_unique_filename(
        filename="default_options-, -Content-Disposition: %s-\n    Do not print the response body to stdout. Rather, download it and store it\n    in a file. The filename is guessed unless specified with --output\n    [filename]. This action is similar to the default behaviour of wget.\n\n    "
    )
    assert (
        var_4
        == "default_options-, -Content-Disposition: %s-\n    Do not print the response body to stdout. Rather, download it and store it\n    in a file. The filename is guessed unless specified with --output\n    [filename]. This action is similar to the default b.\n\n    "
    )
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"
    var_36 = downloads_.filename_from_url(url=var_4, content_type=var_4)
    assert (
        var_36
        == "default_options-, -Content-Disposition: %s-    Do not print the response body to stdout. Rather, download it and store it    in a file. The filename is guessed unless specified with --output    [filename]. This action is similar to the default b.    "
    )


@pytest.mark.xfail(strict=True)
def test_9():
    downloads_.filename_from_url(
        url="", content_type=lambda *args, **kwargs: ["s\n\x0b(", 1086]
    )


def test_10():
    var_10 = downloads_.trim_filename(filename='ULk<\t6TY)"\t3e%b\x0c!\n', max_len=-1)
    assert var_10 == ""
    assert downloads_.PARTIAL_CONTENT == 206
    assert downloads_.CLEAR_LINE == "\r\x1b[K"
    assert (
        downloads_.PROGRESS
        == "{percentage: 6.2f} % {downloaded: >10} {speed: >10}/s {eta: >8} ETA"
    )
    assert downloads_.PROGRESS_NO_CONTENT_LENGTH == "{downloaded: >10} {speed: >10}/s"
    assert downloads_.SUMMARY == "Done. {downloaded} in {time:0.5f}s ({speed}/s)\n"
    assert downloads_.SPINNER == "|/-\\"
