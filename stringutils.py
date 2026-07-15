def capitalize(text):
    """Uppercase the first character; leave everything else untouched."""
    if not text:
        return text
    return text[0].upper() + text[1:]


def slugify(text):
    """Convert text into a lowercase, hyphen-separated slug."""
    import re
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")
