import random
import nltk
from nltk.corpus import wordnet

try:
    wordnet.synsets("example")
except LookupError:
    nltk.download("wordnet")
    nltk.download("omw-1.4")

# Whitelisted synonym replacements
WHITELISTED_SUBSTITUTIONS = {
    "validate": ["authenticate", "verify"],
    "process": ["handle", "execute"],
    "provide": ["offer", "deliver"],
    "enable": ["allow", "facilitate"],
    "reduce": ["minimize", "cut"],
    "improve": ["enhance", "boost"],
    "offer": ["provide", "deliver"]
}

def get_whitelisted_synonym(word):
    if word.lower() in WHITELISTED_SUBSTITUTIONS:
        synonyms = WHITELISTED_SUBSTITUTIONS[word.lower()]
        return random.choice(synonyms)
    return word

def enhance_goal(text):
    tokens = text.strip().split()
    if not tokens:
        return text
    for i, token in enumerate(tokens):
        alt = get_whitelisted_synonym(token)
        if alt != token:
            tokens[i] = alt
            break
    return ' '.join(tokens)