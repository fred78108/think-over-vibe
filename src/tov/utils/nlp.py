"""nlp.py

Provides a set of functions that assist with various NLP and text processing
tasks.
"""

import subprocess
import sys

import spacy

_MODEL_NAME = "en_core_web_sm"
_nlp: spacy.language.Language | None = None


def get_nlp() -> spacy.language.Language:
    """Return a cached spaCy pipeline, downloading the model if needed."""
    global _nlp
    if _nlp is None:
        try:
            _nlp = spacy.load(_MODEL_NAME)
        except OSError:
            subprocess.run(
                [sys.executable, "-m", "spacy", "download", _MODEL_NAME],
                check=True,
            )
            _nlp = spacy.load(_MODEL_NAME)
    return _nlp


def lower_token_no_stop(text: str) -> list[str]:
    """Tokenize text, dropping stopwords and punctuation."""
    doc = get_nlp()(text)
    return [
        token.text.lower()
        for token in doc
        if not token.is_stop and not token.is_punct
    ]
