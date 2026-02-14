import re

text = """After the glimpse I had had of the Martians emerging from the cylinder in which they had come to
the earth from their planet, a kind of fascination paralysed my actions. I remained standing knee-
deep in the heather, staring at the mound that hid them. I was a battleground of fear and curiosity.
I did not dare to go back towards the pit, but I felt a passionate longing to peer into it. I began
walking, therefore, in a big curve, seeking some point of vantage and continually looking at the sand
heaps that hid these new-comers to our earth. Once a leash of thin black whips, like the arms of an
octopus, flashed across the sunset and was immediately withdrawn, and afterwards a thin rod rose
up, joint by joint, bearing at its apex a circular disk that spun with a wobbling motion. What could be
going on there?"""

# TOKENIZER
sep_pattern = r"[^a-zA-Z']+|(?<![a-zA-Z])'|'(?![a-zA-Z])"

# SPLIT TEXT INTO WORDS
tokens = [w for w in re.split(sep_pattern, text) if w]

# ONE SYLLABLE HEURISTIC
# ZERO OR MORE CONSONANTS + ONE VOWEL GROUP + ZERO OR MORE CONSONANTS
syllable_pattern = r"^[^aeiouAEIOU]*[aeiouAEIOU]+[^aeiouAEIOU]*$"

# FIND WORDS THAT MATCH THE HEURISTIC
one_syllable_words = [w for w in tokens if re.match(syllable_pattern, w)]

print("Total words:", len(tokens))
print("One-syllable word count:", len(one_syllable_words))

