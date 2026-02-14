"""
Questions:
1. should some separators be consider words? for example parenthesis have meaning. Or continuation dots (...). Or character & and ?
2. Should numbers be considered words?

Assumptions:
1. words will be composed purely of letters and numbers.
2. Algo is designed to execute only on english language.
"""

import re

# Separator = any run of whitespace or punctuation/symbols.
# Keeps apostrophes ' and ’ out of the separator class so contractions stay intact.
SEPARATORS_RE = re.compile(r"(?:\s+|[^\w'’]+|_+)+")
#SEPARATORS_RE = re.compile(r"(\s+ | ^[A-Z]+ | ^[a-z]+)+")

def tokenize_split(text: str) -> list[str]:
    return [t for t in SEPARATORS_RE.split(text) if t]
    #return [t for t in SEPARATORS_RE.findall(text) if t]
def count_words_in_file(path: str) -> int:
    total = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            tokens = tokenize_split(line)
            total += len(tokens)
    return total

def main():
    path = "test.txt"
    total = count_words_in_file(path)
    print("Total words:", total)

    # Small demo: print first 30 tokens from the file
    with open(path, encoding="utf-8") as f:
        text = f.read()
    tokens = tokenize_split(text)
    print("First tokens:", tokens[:30])

if __name__ == "__main__":
    main()
