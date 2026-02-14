import numpy
import re
import unicodedata
# fsurnames = open("surnames-dev.csv", "r")
# surnames = numpy.loadtxt(fsurnames, delimiter=",", usecols=0, dtype="str")
# print(set(numpy.array(surnames)))
# fsurnames.close()
 
#use regular expressions
global TP, TN, FP, FN

# Helper function to load CSV with normalized keys
def load_csv_to_dict(filename, key_col=0, value_col=1):
    
    result_dict = {}
    with open(filename, "r", encoding='utf-8') as f:
        data_keys = numpy.loadtxt(f, delimiter=",", usecols=key_col, dtype="str")
        f.seek(0)  # Reset file pointer
        data_values = numpy.loadtxt(f, delimiter=",", usecols=value_col, dtype="str")
    
    # Normalize keys and values
    for key, value in zip(data_keys, data_values):
        normalized_key = unicodedata.normalize('NFC', str(key)).strip()
        normalized_value = unicodedata.normalize('NFC', str(value)).strip()
        result_dict[normalized_key] = normalized_value
    
    return result_dict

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
    return name_lower.startswith('y') or name_lower.startswith('w') or name_lower.endswith('wa') or name_lower.endswith('ra') or 'shi' in name_lower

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

#Arabic
def isArabic(name):
    name_lower = name.lower()
    return name_lower.startswith('a') or 'ah' in name_lower

#English
def isEnglish(name):
    name_lower = name.lower()
    return 'ing' in name_lower 

#Dutch
def isDutch(name):
    return 'ko' in name.lower()

#Russian
def isRussian(name):
    name_lower = name.lower()
    return name_lower.endswith('ov') or name_lower.endswith('in')

#polish ???
def isPolish(name):
    name_lower = name.lower()
    return name_lower.endswith('ski') or name_lower.endswith('ska')

#portuguese
def isPortuguese(name):
    name_lower = name.lower()
    return name_lower.endswith('es') or name_lower.endswith('os')

#czech
def isCzech(name):
    name_lower = name.lower()
    return name_lower.endswith('ek') or name_lower.endswith('ak')

#vietnamese
def isVietnamese(name):
    name_lower = name.lower()
    return name_lower.endswith('ng') or name_lower.endswith('nh')



# Metrics Calculation
def calculate_metrics(TP, TN, FP, FN):
    accuracy = (TP + TN) / (TP + TN + FP + FN) if (TP + TN + FP + FN) > 0 else 0
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0
    return accuracy, precision, recall

def findErrors(guessed_nationalities, true_nationalities):
    TP = 0  # True Positive: Predicted Japanese AND actually Japanese
    TN = 0  # True Negative: Predicted NOT Japanese AND actually NOT Japanese
    FP = 0  # False Positive: Predicted Japanese BUT actually NOT Japanese
    FN = 0  # False Negative: Predicted NOT Japanese BUT actually Japanese
    
    for name in guessed_nationalities:
        # Normalize the name for lookup
        normalized_name = unicodedata.normalize('NFC', name).strip()
        
        if normalized_name not in true_nationalities:
            continue
            
        guessed = str(guessed_nationalities[name])
        true = str(true_nationalities[normalized_name])
        
        # Binary classification for Japanese surnames
        guessed_is_japanese = (guessed == "Japanese")
        true_is_japanese = (true == "Japanese")
        
        if guessed_is_japanese and true_is_japanese:
            TP += 1  # Correctly predicted Japanese
        elif not guessed_is_japanese and not true_is_japanese:
            TN += 1  # Correctly predicted NOT Japanese
        elif guessed_is_japanese and not true_is_japanese:
            FP += 1  # Incorrectly predicted Japanese (false alarm)
        elif not guessed_is_japanese and true_is_japanese:
            FN += 1  # Incorrectly predicted NOT Japanese (missed Japanese)

    return TP, TN, FP, FN


guessed_nationalities = {}

# Load CSV with normalized keys
true_nationalities = load_csv_to_dict("surnames-dev.csv", key_col=0, value_col=1)
musicians = list(true_nationalities.keys())


for name in musicians:
    if(isSpanish(name)):
        guessed_nationalities[name] = "Spanish"
    if(isScottish(name)):
        guessed_nationalities[name] = "Scottish"
    if(isKorean(name)):
        guessed_nationalities[name] = "Korean"
    if(isGerman(name)):
        guessed_nationalities[name] = "German"
    if(isFrench(name)):
        guessed_nationalities[name] = "French"
    if(isJapanese(name)):
        guessed_nationalities[name] = "Japanese"
    elif(isChinese(name)):
        guessed_nationalities[name] = "Chinese"
    elif(isGreek(name)):
        guessed_nationalities[name] = "Greek"
    elif(isIrish(name)):
        guessed_nationalities[name] = "Irish"
    elif(isItalian(name)):
        guessed_nationalities[name] = "Italian"
    elif(isArabic(name)):
        guessed_nationalities[name] = "Arabic"
    elif(isEnglish(name)):
        guessed_nationalities[name] = "English"
    elif(isDutch(name)):
        guessed_nationalities[name] = "Dutch"
    elif(isRussian(name)):
        guessed_nationalities[name] = "Russian"
    elif(isPolish(name)):
        guessed_nationalities[name] = "Polish"
    elif(isPortuguese(name)):
        guessed_nationalities[name] = "Portuguese"
    elif(isCzech(name)):
        guessed_nationalities[name] = "Czech"
    
    else:
        guessed_nationalities[name] = "Unknown"


TP, TN, FP, FN = findErrors(guessed_nationalities, true_nationalities)
print("TP:", TP, "TN:", TN, "FP:", FP, "FN:", FN)
accuracy, precision, recall = calculate_metrics(TP, TN, FP, FN)
print("Accuracy:", accuracy, "Precision:", precision, "Recall:", recall)

newfile = open("surnamesTest.csv", "w", encoding='utf-8')
for musician in guessed_nationalities:
    newfile.write(musician + "," + guessed_nationalities[musician] + "\n")
newfile.close()



#Arabic
#Czech
#Chinese 1
#French 1
#German 1
#Russian
#Viatnamese
#Spanish 1
#Portuguese
#Polish
#Korean 1
#Japanese 1
#Irish 1
#Dutch
#English
#Italian 1
#Scottish 1
#Greek