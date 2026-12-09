from spam_filter import has_repeated_chars, has_link, is_spam


# ---- repeated characters ----

def test_long_run_of_letters_is_flagged():
    assert has_repeated_chars("A" * 24) is True


def test_long_run_of_punctuation_is_flagged():
    assert has_repeated_chars("!" * 20) is True


def test_normal_text_is_not_flagged():
    assert has_repeated_chars("hello everyone") is False


def test_double_letters_are_not_flagged():
    assert has_repeated_chars("coffee book") is False


def test_stretched_but_legit_words_are_not_flagged():
    assert has_repeated_chars("LETS GOOOOOO") is False
    assert has_repeated_chars("loooooool") is False


def test_empty_string_does_not_crash():
    assert has_repeated_chars("") is False


def test_boundary_at_the_limit():
    assert has_repeated_chars("a" * 10) is False   # exactly max_run
    assert has_repeated_chars("a" * 11) is True    # one more


def test_custom_limit():
    assert has_repeated_chars("a" * 4, max_run=3) is True


# ---- links ----

def test_http_link_is_flagged():
    assert has_link("check my channel https://youtube.com/xyz") is True


def test_link_without_scheme_is_flagged():
    assert has_link("FREE GIFT CARDS click bit.ly/x7Qa") is True
    assert has_link("10x your money now www.getrich.example") is True
    assert has_link("join my telegram t.me/signals_vip") is True


def test_plain_text_has_no_link():
    assert has_link("can someone explain what a decorator is?") is False


def test_code_style_text_is_not_a_link():
    assert has_link("json.load with open(), check the docs") is False
    assert has_link("bro really named a file final_final2.py") is False


def test_empty_string_has_no_link():
    assert has_link("") is False


# ---- combined ----

def test_is_spam_combines_rules():
    assert is_spam("AAAAAAAAAAAAAAAA") is True
    assert is_spam("visit www.spam.com") is True
    assert is_spam("good stream today") is False