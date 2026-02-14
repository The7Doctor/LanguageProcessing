"""
# The vowels to use are a, e, i, o, and u

Use the (imperfect) heuristic that one syllable words consist of zero or more consonants, 
followed by one or more vowels, followed by zero or more consonants (i.e., there is only one group of vowels in the word)
"""
import re
from token import tokenize_split, SEPARATORS_RE

VOWELS = r"[aeiou]"
HEURISTIC = r"^[^aeiou]*[aeiou]+[^aeiou]*$"

def id_one_syllable(tokens):
    single = []
    for word in tokens:
        # Normalize word to satisgy heuristic.
        word = word.lower()
        word = re.sub(r"^[^a-z]+|[^a-z]+$", "", word)

        if(re.match(r"^[^aeiou]*[aeiou]+[^aeiou]*$", word)):
            single.append(word)

    return single


def main():
    print("start")

    path = "WOTW.txt"

    with open(path, encoding="utf-8") as f:
        text = f.read()

    tokens = tokenize_split(text)
    #print("tokens:", tokens[:])

    single_syllables = id_one_syllable(tokens)
    print("One syllable: ", single_syllables)
    print(len(single_syllables))

if __name__ == "__main__": main()