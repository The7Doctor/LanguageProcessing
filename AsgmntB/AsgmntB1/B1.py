import numpy
# fsurnames = open("surnames-dev.csv", "r")
# surnames = numpy.loadtxt(fsurnames, delimiter=",", usecols=0, dtype="str")
# print(set(numpy.array(surnames)))
# fsurnames.close()
 


#Spanish
def isSpanish(name):
    name_lower = name.lower()
    return name_lower.endswith('as') or name_lower.endswith('ez') or name_lower.endswith('o') or name_lower.endswith('a')

#Scottish
def isScottish(name):
    name_lower = name.lower()
    return name_lower.startswith('mac') or name_lower.startswith('mc') or name_lower.endswith('on')

#Korean
def isKorean(name):
    return len(name) <= 4

#German
def isGerman(name):
    name_lower = name.lower()
    return 'sh' in name_lower or 'ch' in name_lower 

#French
def isFrench(name):
    name_lower = name.lower()
    return 'la' in name_lower or 'le' in name_lower or name_lower.endswith('er')

#Japanese
def isJapanese(name):
    name_lower = name.lower()
    return name_lower.startswith('y') or name_lower.startswith('w') or name_lower.endswith('wa') or name_lower.endswith('ra')

#Chinese
def isChinese(name):
    name_lower = name.lower()
    return name_lower.startswith('y') or name_lower.endswith('ng')

#Greek
def isGreek(name):
    name_lower = name.lower()
    return name_lower.endswith('os') or name_lower.endswith('is') or name_lower.endswith('as') or name_lower.endswith('ou')

#Irish
def isIrish(name):
    name_lower = name.lower()
    return name_lower.startswith('o')

#Italian
def isItalian(name):
    name_lower = name.lower()
    return name_lower.endswith('i') or name_lower.endswith('o')


guessed_nationalities = {}

fmusicians = open("musician_surnames.csv", "r")
musicians = numpy.loadtxt(fmusicians, delimiter=",", usecols=0, dtype="str")
fmusicians.close()


for name in numpy.array(musicians):
    if(isSpanish(name)):
        guessed_nationalities[name] = "Spanish"
    elif(isScottish(name)):
        guessed_nationalities[name] = "Scottish"
    elif(isKorean(name)):
        guessed_nationalities[name] = "Korean"
    elif(isGerman(name)):
        guessed_nationalities[name] = "German"
    elif(isFrench(name)):
        guessed_nationalities[name] = "French"
    elif(isJapanese(name)):
        guessed_nationalities[name] = "Japanese"
    elif(isChinese(name)):
        guessed_nationalities[name] = "Chinese"
    elif(isGreek(name)):
        guessed_nationalities[name] = "Greek"
    elif(isIrish(name)):
        guessed_nationalities[name] = "Irish"
    elif(isItalian(name)):
        guessed_nationalities[name] = "Italian"
    else:
        guessed_nationalities[name] = "Unknown"

newfile = open("musiciansTest.csv", "w")
for musician in guessed_nationalities:
    newfile.write(musician + "," + guessed_nationalities[musician] + "\n")
newfile.close()

#Arabic
#Czech
#Chinese
#French
#German
#Russian
#Viatnamese
#Spanish
#Portuguese
#Polish
#Korean
#Japanese
#Irish
#Dutch
#Arabic
#English
#Italian
#Scottish
#Greek