import pytest
from unittest.mock import patch

from httpie import downloads
from httpie.downloads import (
    filename_from_url,
    get_unique_filename,
)

@pytest.mark.parametrize(
    ('url', 'content_type', 'expected'),
    [
        #File name taken from path
        ("https://example.com/file.txt", None, "file.txt"),
        ("https://example.com/hello%20world", None, "hello%20world"),
        ("https://example.com/en/docs/guide/", None, "guide"),
        ("https://example.com/docs/guide/", None, "guide"),
        ("https://example.com/shapes/BOX", None, "BOX"), # Added after mutmut

        # Empty path, index
        ("https://example.com", None, 'index'),
        ("https://example.com/", None, 'index'),
        ("https://example.com///", None, 'index'),

        # Name already has a ., content type ignored
        ("https://example.com/file.tar.gz", "application/pdf", "file.tar.gz"),
        ("https://example.com/v1.0", "text/plain", "v1.0"),

        # no dot and empty or none content, no change
        ("https://example.com/file", None, "file"),
        ("https://example.com/file", "", "file"),

        # no dot with content type, extension added
        ("https://example.com/docs/guide", "application/pdf", "guide.pdf"),
        ("https://example.com/file", "text/plain", "file.txt"),
        ("https://example.com/file", "text/html; charset=utf8", "file.html"),
        ("https://example.com/file", "hey-boa/tarde", "file"),

    ],
)
def test_filename_from_url(url, content_type, expected):
    assert filename_from_url(url, content_type) == expected


@pytest.mark.parametrize(
    ('taken', 'expected'),
    [
        (set(),                    "foo.txt"),
        ({"foo.txt"},              "foo.txt-1"),
        ({"foo.txt", "foo.txt-2"}, "foo.txt-1"),
        ({"foo.txt", "foo.txt-1", "foo.txt-2"}, "foo.txt-3"),
    ],
)
def test_get_unique_filename(taken, expected):
    def fake_exists(name):
        return name in taken
    assert get_unique_filename("foo.txt", fake_exists) == expected

@pytest.mark.parametrize(
    ('long_name','longname_taken','expected'),
    [
        # Validos
        ("a"*255, set(), "a"*255), # 255 carateres sem a ext
        ("a"*251 + ".txt", set(), "a"*251 + ".txt"), # 255 caracteres com a ext
        ("a"*249 + ".txt", {"a"*249 + ".txt", "a"*249 + ".txt-1"}, "a"*249 + ".txt-2"), # 255 caracteres com ext mais traço numero
        ("a"*249 + ".txt", {"a"*249 + ".txt", "a"*249 + ".txt-1", "a"*249 + ".txt-2"}, "a"*249 + ".txt-3"), # igual mas ve que tem 2
        ("a"*249 + ".txt", {"a"*249 + ".txt"} | {"a"*249 + f".txt-{i}" for i in range(1, 10)}, "a"*248 + ".txt-10"), # quando chega ao 10 excede o limite entao corta o nome
        ("a"*300 + ".txt", set(), "a"*251 + ".txt"), # por default ja grande corta o nome
        ("a." + 300* "x" , set(), "a." + 253 * "x"),  # extensao enorme
        ("a." + 253 * "x", {"a." + 253 * "x"}, "a." + 251 * "x" +"-1") # extensao enorme com um ja igual

    ],
)
def test_longname_get_unique_filename(long_name, longname_taken, expected):
    def fake_exists(name):
        return name in longname_taken
    assert get_unique_filename(long_name, fake_exists) == expected

