import re

URL_PATTERN = re.compile(
    r"(https?://|www\.|\bt\.me/|\b\w+\.(com|net|org|xyz|io|ly|me|co)\b)",
    re.IGNORECASE,
)


def has_repeated_chars(text, max_run=10):
    """True if any single character repeats more than max_run times in a row."""
    pattern = rf"(.)\1{{{max_run},}}"
    return re.search(pattern, text, re.DOTALL) is not None


def has_link(text):
    """True if the text contains a URL or a link-like domain."""
    return URL_PATTERN.search(text) is not None


def is_spam(text):
    """A message is spam if any rule flags it."""
    return has_repeated_chars(text) or has_link(text)