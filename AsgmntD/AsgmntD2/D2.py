#CS4364 Assignment D2
#Jose Ribota
#Angel Moreno
#February 03 2026


import re


# Sample text from "The War of the Worlds", although for my code I read it from a txt file.
wotw = """
After the glimpse I had had of the Martians emerging from the cylinder in which they had come to
the earth from their planet, a kind of fascination paralysed my actions. I remained standing knee-
deep in the heather, staring at the mound that hid them. I was a battleground of fear and curiosity.

I did not dare to go back towards the pit, but I felt a passionate longing to peer into it. I began
walking, therefore, in a big curve, seeking some point of vantage and continually looking at the sand
heaps that hid these new-comers to our earth. Once a leash of thin black whips, like the arms of an
octopus, flashed across the sunset and was immediately withdrawn, and afterwards a thin rod rose
up, joint by joint, bearing at its apex a circular disk that spun with a wobbling motion. What could be
going on there?
                                            From Chapter 5 of The War of the Worlds, by H. G. Wells
"""

test = "heaps that hid these new-comers to our earth. Once a leash of thin black whips, like "

#regex to split by words seprators
seperators_split = r"(?:\s+|[^\w'’]+|_+)+"

#main regex used to find one syllable words
vowels_find = r"^[^aeiou]*[aeiou]+[^aeiou]*$"

# other regex made that had the same results
vowels = r"\b[^aeiou]*[aeiou]+[^aeiou]*\b"

# tokenize to find all words
#words = re.split(seperators_split, wotw)
words  = [j for j in re.split(seperators_split, wotw) if j]
#print("All words:", words)

# find one syllable words
one_syllable = [i for i in words if re.match(vowels_find, i.lower())]
print(one_syllable)
print(len(one_syllable))

#--- OUTPUT ---
# We found 110 one syllable words in the sample text 'wotw'