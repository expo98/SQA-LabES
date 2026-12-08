#  Pynguin-generated suite (pynguin/generated_fixed/test_urljoin_unit.py), unchanged except
#  for the import: it now targets the real youtube_dl.utils instead of the extracted copy.
#  Run with PYTHONPATH=bip13-fixed/youtube-dl or PYTHONPATH=bip13-buggy/youtube-dl.
#  This file was automatically generated using Pynguin.

import pytest
import sys
import youtube_dl.utils

urljoin_unit_ = sys.modules["youtube_dl.utils"]


def test_0():
    urljoin_unit_.urljoin(base={}, path=":$7\\KOi|SLNL1AIIDV*")


def test_1():
    urljoin_unit_.urljoin(base=bool, path=b"z")


def test_2():
    var_0 = urljoin_unit_.urljoin(base=bool, path=b"z")
    urljoin_unit_.urljoin(base=582, path=var_0)


@pytest.mark.xfail(strict=True)
def test_3():
    urljoin_unit_.urljoin(base=b"\xa0\xf0\x9f\xd4\xfa\xf4\xe1\x1b\x82N", path="]")


def test_4():
    urljoin_unit_.urljoin(base="^(?:[a-zA-Z][a-zA-Z0-9+-.]*:)?//", path="I!f4uJB}.qNuH")


def test_5():
    var_50 = ""
    urljoin_unit_.urljoin(base=var_50, path=var_50)
    var_57 = dict
    urljoin_unit_.urljoin(base=var_57, path=var_57)
    urljoin_unit_.urljoin(base=set(), path="utf-8 ^(?:[a-zA-Z][a-zA-Z0-9+-.]*:)?//")
