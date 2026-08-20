"""tree.py

Implements a decision tree using scikit-learn as a classifier.
"""

from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import CountVectorizer

from tov.utils import lower_token_no_stop

vectorizer: CountVectorizer | None = None
classifier: RandomForestClassifier | None = None


def train_decision_tree(text: list[str], labels: list[str]) -> None:
    """Trains a decision tree classifier based on the incoming text.

    Fits the module-level vectorizer and classifier globals in place.

    Args:
        text (list[str]): Raw text (no removal of stop words, etc)
        labels (list[str]): Category label for each text entry
    """
    global vectorizer, classifier

    vectorizer = CountVectorizer(
        tokenizer=lower_token_no_stop, token_pattern=None, lowercase=False
    )
    features = vectorizer.fit_transform(text)

    classifier = RandomForestClassifier(n_estimators=100, random_state=42)
    classifier.fit(features, labels)


def predict_with_tree(text: list[str]) -> list[str]:
    """Predicts labels for the incoming text using the trained globals.

    Args:
        text (list[str]): The text to classify

    Returns:
        list[str]: The predicted labels
    """
    if vectorizer is None or classifier is None:
        raise RuntimeError("train_decision_tree must be called before predict_with_tree")

    features = vectorizer.transform(text)
    return classifier.predict(features).tolist()
