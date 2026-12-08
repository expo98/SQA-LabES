from youtube_dl.utils import urljoin


# ---------------------------------------------------------------------------
# A. Invalid path -> None
# ---------------------------------------------------------------------------

def test_a1_empty_path_returns_none():
    assert urljoin('http://foo.de/', '') is None


def test_a2_none_path_returns_none():
    assert urljoin('http://foo.de/', None) is None


def test_a3_non_string_path_returns_none():
    assert urljoin('http://foo.de/', 123) is None


# ---------------------------------------------------------------------------
# B. Path is already an absolute URL -> returned unchanged
# ---------------------------------------------------------------------------

def test_b1_https_path_with_valid_base():
    assert urljoin('http://foo.de/', 'https://bar.com/z') == 'https://bar.com/z'


def test_b2_http_path_without_base():
    assert urljoin(None, 'http://bar.com/z') == 'http://bar.com/z'


def test_b3_protocol_relative_path_without_base():
    assert urljoin(None, '//bar.com/z') == '//bar.com/z'


def test_b4_other_scheme_path_with_valid_base():
    assert urljoin('http://foo.de/', 'rtmp://bar.com/z') == 'rtmp://bar.com/z'


def test_b5_other_scheme_path_without_base():
    assert urljoin(None, 'rtmp://bar.com/z') == 'rtmp://bar.com/z'


def test_b6_other_scheme_path_with_invalid_base():
    assert urljoin('ftp://foo.de/', 'rtmp://bar.com/z') == 'rtmp://bar.com/z'


def test_b7_scheme_with_plus_sign_without_base():
    assert urljoin(None, 'svn+ssh://bar.com/z') == 'svn+ssh://bar.com/z'


def test_b8_scheme_starting_with_digit_is_not_absolute():
    assert urljoin(None, '1abc://bar.com/z') is None


# ---------------------------------------------------------------------------
# C. Invalid base with a relative path -> None
# ---------------------------------------------------------------------------

def test_c1_none_base_returns_none():
    assert urljoin(None, 'a') is None


def test_c2_empty_base_returns_none():
    assert urljoin('', 'a') is None


def test_c3_ftp_base_returns_none():
    assert urljoin('ftp://foo.de/', 'a') is None


def test_c4_base_without_scheme_returns_none():
    assert urljoin('foo.de/', 'a') is None


# ---------------------------------------------------------------------------
# D. Normal join of base and path
# ---------------------------------------------------------------------------

def test_d1_relative_path():
    assert urljoin('http://foo.de/', 'a/b') == 'http://foo.de/a/b'


def test_d2_path_starting_with_slash_replaces_base_path():
    assert urljoin('http://foo.de/x/', '/a') == 'http://foo.de/a'


def test_d3_base_without_trailing_slash_replaces_last_segment():
    assert urljoin('http://foo.de/x/y', 'a') == 'http://foo.de/x/a'


def test_d4_parent_directory_path():
    assert urljoin('http://foo.de/x/y/', '../a') == 'http://foo.de/x/a'


def test_d5_path_with_query_string():
    assert urljoin('https://foo.de/x/', 'a?q=1') == 'https://foo.de/x/a?q=1'


def test_d6_protocol_relative_base():
    assert urljoin('//foo.de/x/', 'a') == '//foo.de/x/a'


# ---------------------------------------------------------------------------
# E. Bytes are accepted and treated as text
# ---------------------------------------------------------------------------

def test_e1_bytes_base():
    assert urljoin(b'http://foo.de/', 'a') == 'http://foo.de/a'


def test_e2_bytes_path():
    assert urljoin('http://foo.de/', b'a') == 'http://foo.de/a'
