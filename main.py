import string

def create_hashtag(text: str) -> str:
    if not text:
        return "#"

    cleaned_words = []
    for word in text.lower().split():
        clean_word = word.strip(string.punctuation)
        if clean_word:
            cleaned_words.append(clean_word.capitalize())

    hashtag = "".join(cleaned_words)
    hashtag = hashtag[:140]

    return f"#{hashtag}"


test_cases = [
    "Hello, World!",
    "Programming is-fun!!!",
    "   test   with   spaces  ",
    "",
    "A" * 150
]
for test in test_cases:
    print(f"'{test}' → {create_hashtag(test)}")