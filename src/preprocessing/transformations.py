"""Preprocessing transformations transcribed from the supplied Colab notebooks.

E3b requires the frozen mapping generated from the training split. Pass that
mapping explicitly; this module never learns mappings from validation/test data.
"""
import re
import unicodedata
from typing import Mapping


def e1_basic_normalization(text):
    text = unicodedata.normalize("NFC", str(text))
    text = re.sub(r"https?://\S+|www\.\S+", "[URL]", text)
    text = re.sub(r"@\w+", "[USER]", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def e3a_normalize_elongation(text, max_repeat=3):
    text = str(text)

    def process_token(match):
        token = match.group(0)
        if any(ch.isupper() for ch in token):
            return token
        return re.sub(
            r"([a-z])\1{" + str(max_repeat) + r",}",
            lambda m: m.group(1) * max_repeat,
            token
        )

    return re.sub(r"[A-Za-z]+", process_token, text)


def e3b_normalize_spelling(text, spelling_mapping: Mapping[str, str]):
    """Apply the frozen E3b word mapping, preserving [URL] and [USER]."""
    protected = {}

    def protect(match):
        key = f"ZXQPLACEHOLDER{len(protected)}QXZ"
        protected[key] = match.group(0)
        return key

    text = re.sub(r"\[(?:URL|USER)\]", protect, str(text))

    def replace(match):
        token = match.group(0)
        return spelling_mapping.get(token.lower(), token)

    text = re.sub(r"\b[A-Za-z]+\b", replace, text)

    for key, value in protected.items():
        text = text.replace(key, value)

    return text


E4_MAPPING = {
    "can't": "cannot", "cannot": "cannot", "won't": "will not",
    "don't": "do not", "doesn't": "does not", "didn't": "did not",
    "isn't": "is not", "aren't": "are not", "wasn't": "was not",
    "weren't": "were not", "haven't": "have not", "hasn't": "has not",
    "hadn't": "had not", "wouldn't": "would not", "couldn't": "could not",
    "shouldn't": "should not", "mustn't": "must not", "needn't": "need not",
    "i'm": "i am", "you're": "you are", "we're": "we are",
    "they're": "they are", "it's": "it is", "that's": "that is",
    "there's": "there is", "here's": "here is", "what's": "what is",
    "who's": "who is", "i've": "i have", "you've": "you have",
    "we've": "we have", "they've": "they have", "i'll": "i will",
    "you'll": "you will", "we'll": "we will", "they'll": "they will",
    "i'd": "i would", "you'd": "you would", "we'd": "we would",
    "they'd": "they would", "gonna": "going to", "wanna": "want to",
    "gotta": "got to", "kinda": "kind of", "sorta": "sort of",
    "lemme": "let me", "gimme": "give me", "dunno": "do not know",
    "outta": "out of", "lotta": "lot of", "hafta": "have to"
}


def e4a_normalize_contractions(text):
    pattern = re.compile(
        r"\b(" + "|".join(
            re.escape(k) for k in sorted(E4_MAPPING, key=len, reverse=True)
        ) + r")\b",
        flags=re.IGNORECASE
    )

    def replace(match):
        original = match.group(0)
        replacement = E4_MAPPING[original.lower()]
        if original.isupper():
            return replacement.upper()
        if original.istitle():
            return replacement.title()
        return replacement

    return pattern.sub(replace, str(text))


def e4b_normalize_hashtags_punctuation(text):
    text = str(text)
    text = re.sub(r"(?<!\w)#(?=\w)", "", text)
    text = re.sub(r"([!?.,;:])\1+", r"\1", text)
    return text


def e5_normalize_text(text, spelling_mapping):
    """E5 untagged order as specified in the E5 notebook."""
    text = e1_basic_normalization(text)
    text = e3a_normalize_elongation(text)
    text = e3b_normalize_spelling(text, spelling_mapping)
    text = e4a_normalize_contractions(text)
    text = e4b_normalize_hashtags_punctuation(text)
    return text
