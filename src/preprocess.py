import re
import unicodedata


def normalize(text):
    idx_map = []
    out = []

    for i, ch in enumerate(text):

        if ch.isspace():
            ch = " "

        ch = unicodedata.normalize("NFKC", ch)

        if re.match(r"[A-Za-z0-9 ]", ch):
            out.append(ch.lower())
            idx_map.append(i)

    normalized_text = re.sub(
        r"\s+",
        " ",
        "".join(out)
    ).strip()

    return normalized_text