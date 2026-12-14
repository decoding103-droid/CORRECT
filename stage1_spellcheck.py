
import re
from spellchecker import SpellChecker

spell = SpellChecker(distance=2)

CUSTOM_WORDS = {
    "tody": "today",
    "luved": "loved",
    "frnd": "friend",
    "frnds": "friends",
    "dont": "don't",
    "doesnt": "doesn't",
    "didnt": "didn't",
    "havent": "haven't",
    "hasnt": "hasn't",
    "isnt": "isn't",
    "wasnt": "wasn't",
    "wont": "won't",
    "cant": "can't",
    "couldnt": "couldn't",
    "wouldnt": "wouldn't",
    "shouldnt": "shouldn't",
    "pls": "please",
    "plz": "please",
    "bcz": "because",
    "recieved": "received",
    "mesage": "message",
    "realy": "really",
    "u": "you",
}


def preserve_case(original, corrected):
    if original.isupper():
        return corrected.upper()
    if original.istitle():
        return corrected.capitalize()
    return corrected


def correct_spelling(text):
    if not isinstance(text, str) or not text.strip():
        return "Please enter some text."

    # Context-aware informal language
    text = re.sub(
        r"\bur(?=\s+(?:coming|going|working|doing|studying|trying|looking|waiting))",
        "you're",
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r"\bur\b",
        "your",
        text,
        flags=re.IGNORECASE
    )

    # Context-aware spelling correction
    text = re.sub(
        r"\b(realy|really|very|so|quite)\s+exited(?=\s+about)",
        lambda m: (
            "really excited"
            if m.group(1).lower() == "realy"
            else m.group(1) + " excited"
        ),
        text,
        flags=re.IGNORECASE
    )

    def replace_word(match):
        word = match.group(0)
        lower_word = word.lower()

        if lower_word in CUSTOM_WORDS:
            return preserve_case(word, CUSTOM_WORDS[lower_word])

        if len(word) <= 3 or word[0].isupper():
            return word

        if lower_word not in spell:
            suggestion = spell.correction(lower_word)

            if suggestion:
                return preserve_case(word, suggestion)

        return word

    return re.sub(
        r"[A-Za-z]+(?:'[A-Za-z]+)?",
        replace_word,
        text
    )


if __name__ == "__main__":

    test_sentences = [
        "Tody i went to park and there i saw a dogs. I luved it and wanted to be frnds with it.",
        "I dont know why u havent replied to my message.",
        "Pls tell me when ur coming to college.",
        "yesterday i recieved an important mesage from my frnd.",
        "I am realy exited about the competition.",
        "Anisha is working on her python project.",
        "The weather is beautiful today.",
        "I like ur new laptop."
    ]

    print("\n======================================")
    print("       CORRECT - STAGE 1 TEST")
    print("======================================")

    for i, sentence in enumerate(test_sentences, start=1):
        result = correct_spelling(sentence)

        print(f"\nTEST {i}")
        print("Original :", sentence)
        print("Stage 1  :", result)
        print("-" * 60)

    print("\nSTAGE 1 TEST COMPLETED!")
