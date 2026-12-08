import pytest
import errno
from unittest.mock import patch
from httpie.downloads import (
    trim_filename,
    get_filename_max_length,
    trim_filename_if_needed,
)

@pytest.mark.parametrize(
    ('filename', 'max_len', 'expected'),
    [
        ("note.txt",9, "note.txt"),
        ("note.txt", 8, "note.txt"),
        ("note.txt", 7, "not.txt"),
        ("note.txxxxt", 7, "note.tx"),
        ("note.txxxxxt", 7, "note.tx"),
    ],
)
def test_trim_filename(filename, max_len, expected):
    assert trim_filename(filename, max_len) == expected

def test_get_filename_max_length_returns_os_value():
    with patch("os.pathconf", return_value=144):
        assert get_filename_max_length(".") == 144

def test_get_filename_max_length_defaults_to_255_on_einval():
    with patch("os.pathconf", side_effect=OSError(errno.EINVAL, "invalid")):
        assert get_filename_max_length(".") == 255

def test_get_filename_max_length_raises_on_other_errors():
    with patch("os.pathconf", side_effect=OSError(errno.E2BIG, "invalid")):
        with pytest.raises(OSError):
            get_filename_max_length(".")


@pytest.mark.parametrize(
    ('filename', 'extra', 'expected'),
    [
        ("foo.txt", 0, "foo.txt"),
        ("foo.txt", 1, "foo.txt"),
        (300 * "a", 0, 255 * "a"),
        (300 * "a", 1, 254 * "a"),
    ]
)
def test_trim_filename_if_needed(filename, extra, expected):
    assert trim_filename_if_needed(filename, ".", extra) == expected

def test_trim_filename_if_needed_filename_as_big_as_limit():
    filename = "a" * 20
    with patch("httpie.downloads.get_filename_max_length", return_value = 20):
        result = trim_filename_if_needed(filename, ".", )
    assert filename == result
