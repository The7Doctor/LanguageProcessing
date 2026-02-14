#bigram frequencies for english names ;most frequent n least frequent

import itertools
import re
from collections import Counter
import string
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

#local variables
filename = 'surnames-dev.csv'
testFile = 'surnames-test.csv'
rusEngFile = 'Russian-and-English-dev.txt'


alphabet = string.ascii_lowercase
global TP, TN, FP, FN 


#csv data load into two arrays
def csv_data(filename):
    f = open(filename, 'r', encoding='utf-8')
    names, nationalities = np.loadtxt(f, delimiter=',', usecols=(0,1), dtype=str).T
    f.close()
    return names, nationalities


#vectorize y labels for english and russian nationalities
def vectorize_english_nations(nationalities):
    allNations = np.array(nationalities)
    result = np.zeros(len(allNations), dtype=int)
    for i, nation in enumerate(allNations):
        if nation.lower() == 'english':
            result[i] = 1
        else:
            result[i] = 0
    return result

def vectorize_russian_nations(nationalities):
    allNations = np.array(nationalities)
    result = np.zeros(len(allNations), dtype=int)
    for i, nation in enumerate(allNations):
        if nation.lower() == 'russian':
            result[i] = 1
        else:
            result[i] = 0
    return result


#unigram vectorization for names
def character_unigram_vector(name):
    vec = np.zeros(26)
    name = name.lower()
    for char in name:
        if char in alphabet:
            vec[ord(char) - ord('a')] += 1
    return vec

def vectorize_unigram_names(names):
    X = np.zeros((len(names), 26))
    for i, name in enumerate(names):
        X[i] = character_unigram_vector(name)
    return X

#bigram vectorization for names
def character_bigram_vector(name):
    vec = np.zeros(26 * 26)
    name = name.lower()
    for i in range(len(name) - 1):
        bigram = name[i:i+2]
        if all(ch in alphabet for ch in bigram):
            idx = (ord(bigram[0]) - ord('a')) * 26 + (ord(bigram[1]) - ord('a'))
            vec[idx] += 1
    return vec

def vectorize_bigram_names(names):
    X = np.zeros((len(names), 26 * 26))
    for i, name in enumerate(names):
        X[i] = character_bigram_vector(name)
    return X





#methods to display and analyze the data
def plot_scores(model, X, y, threshold=0.5, title="Model scores"):
    scores = model.predict(X)

    plt.figure(figsize=(8, 4))
    plt.scatter(scores[y == 0], np.zeros_like(scores[y == 0]),
                alpha=0.5, label="Non-Russian")
    plt.scatter(scores[y == 1], np.ones_like(scores[y == 1]),
                alpha=0.5, label="Russian")

    plt.axvline(threshold, linestyle="--", label="Threshold")

    plt.yticks([0, 1], ["Non-Russian", "Russian"])
    plt.xlabel("Linear regression score")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.show()


def evaluate_model(model, x, y):
    predictions = model.predict(x)
    predictions_binary = (predictions >= 0.5).astype(int)  # Use 0.5 threshold instead of round
    
    TP = np.sum((predictions_binary == 1) & (y == 1))
    TN = np.sum((predictions_binary == 0) & (y == 0))
    FP = np.sum((predictions_binary == 1) & (y == 0))
    FN = np.sum((predictions_binary == 0) & (y == 1))
    
    total = TP + TN + FP + FN
    accuracy = (TP + TN) / total if total > 0 else 0
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0
    
    return accuracy, precision, recall


def find_misclassifiedRussian(model, names, y_true, x_vectors):
    predictions = model.predict(x_vectors)
    predictions_binary = (predictions >= 0.5).astype(int)
    
    # Non-Russian misclassified as Russian (FP)
    false_positives = np.where((predictions_binary == 1) & (y_true == 0))[0]
    non_russian_as_russian = names[false_positives[0]] if len(false_positives) > 0 else None
    
    # Russian misclassified as non-Russian (FN)
    false_negatives = np.where((predictions_binary == 0) & (y_true == 1))[0]
    russian_as_non_russian = names[false_negatives[0]] if len(false_negatives) > 0 else None
    
    return non_russian_as_russian, russian_as_non_russian

def find_misclassifiedEnglish(model, names, y_true, x_vectors):
    predictions = model.predict(x_vectors)
    predictions_binary = (predictions >= 0.5).astype(int)
    
    # English misclassified as Non-English (FN)
    false_negatives = np.where((predictions_binary == 0) & (y_true == 1))[0]
    english_as_non_english = names[false_negatives[0]] if len(false_negatives) > 0 else None
    
    # Non-English misclassified as English (FP)
    false_positives = np.where((predictions_binary == 1) & (y_true == 0))[0]
    non_english_as_english = names[false_positives[0]] if len(false_positives) > 0 else None
    
    return english_as_non_english, non_english_as_english



#linear regression model to predict russian

def createLinearRegressionModel(x, y): 
    model = LinearRegression()
    model.fit(x, y)
    return model



def most_frequent_bigrams(names, nationalities=None, top_n=100, only_english=True):
    counter = Counter()
    for i, name in enumerate(names):
        if nationalities is not None and only_english:
            if str(nationalities[i]).lower() != 'english':
                continue
        nm = name.lower()
        for j in range(len(nm) - 1):
            bg = nm[j:j+2]
            if all(ch in alphabet for ch in bg):
                counter[bg] += 1
    return counter.most_common(top_n)


def bigram_informativeness(names, nationalities, top_n=20, alpha=0.5):
    """
    Returns bigrams sorted by informativeness between English and Russian.
    Score = |log-odds( P(bigram|English) / P(bigram|Russian) )|.
    Least informative => score near 0 (similar freq in both), or zero-occurrence in both.
    """
    bigrams = [a + b for a in alphabet for b in alphabet]
    cnt_eng = {bg: 0 for bg in bigrams}
    cnt_rus = {bg: 0 for bg in bigrams}
    for name, nat in zip(names, nationalities):
        nm = ''.join(ch for ch in str(name).lower() if ch in alphabet)
        for i in range(len(nm) - 1):
            bg = nm[i:i+2]
            if nat.lower() == 'english':
                cnt_eng[bg] += 1
            elif nat.lower() == 'russian':
                cnt_rus[bg] += 1

    N_eng = sum(cnt_eng.values())
    N_rus = sum(cnt_rus.values())
    V = len(bigrams)
    results = []
    for bg in bigrams:
        p_eng = (cnt_eng[bg] + alpha) / (N_eng + alpha * V)
        p_rus = (cnt_rus[bg] + alpha) / (N_rus + alpha * V)
        log_odds = np.log(p_eng / p_rus)
        score = abs(log_odds)
        results.append((bg, score, cnt_eng[bg], cnt_rus[bg]))

    # least informative first
    results.sort(key=lambda x: x[1])
    return results[:top_n]


#Main code

train_names, train_nats = csv_data(filename)
y_train = vectorize_russian_nations(train_nats) 
x_train = vectorize_bigram_names(train_names) 


model = createLinearRegressionModel(x_train, y_train)
train_acc, train_prec, train_rec = evaluate_model(model, x_train, y_train)

print("TRAIN RESULTS")
print(f"Accuracy : {train_acc:.4f}")
print(f"Precision: {train_prec:.4f}")
print(f"Recall   : {train_rec:.4f}")

print("\n" + "=" * 60)

# Test data

x_test_names, y_test_nats = csv_data(testFile)
y_test = vectorize_russian_nations(y_test_nats)
x_test = vectorize_bigram_names(x_test_names)
test_acc, test_prec, test_rec = evaluate_model(model, x_test, y_test)

print("TEST RESULTS")
print(f"Accuracy : {test_acc:.4f}")
print(f"Precision: {test_prec:.4f}")
print(f"Recall   : {test_rec:.4f}")

#  inspect learned weights
print("\nTop learned character weights:")
# for ch, w in sorted(zip(alphabet, model.coef_), key=lambda x: -x[1])[:10]:
#     print(f"{ch}: {w:.4f}")

# bigrams = [a + b for a in alphabet for b in alphabet]
# for bg, w in sorted(zip(bigrams, model.coef_), key=lambda x: -x[1]):
#     print(f"{bg}: {w:.8f}")


englishFN, englishFP = find_misclassifiedEnglish(model, x_test_names, y_test, x_test)
print(f"\nEnglish misclassified as Non-English: {englishFN}"
      f"\nNon-English misclassified as English: {englishFP}")


# frqunt = most_frequent_bigrams(train_names, train_nats, top_n=20, only_english=True)
# print("\nMost frequent bigrams in English names:")
# for bigram, count in frqunt:
#     print(f"{bigram}: {count}") 


print("counts using only Russian and English txt file")
names, nats = csv_data(rusEngFile)
x_test_RusEng = vectorize_bigram_names(names)
y_test_RusEng = vectorize_russian_nations(nats)
frequent = most_frequent_bigrams(names, nats, top_n=20, only_english=True)
testAcc, testPrec, testRec = evaluate_model(model, x_test_RusEng, y_test_RusEng)
print(f"\nTest accuracy on Russian-English file: {testAcc:.4f}")
print(f"Test precision on Russian-English file: {testPrec:.4f}")
print(f"Test recall on Russian-English file: {testRec:.4f}")



# print("\nMost frequent bigrams in English names (Russian and English file):")  
# for bigram, count in frequent:
#     print(f"{bigram}: {count}")


# least = bigram_informativeness(train_names, train_nats, top_n=30)
# for bg, score, ce, cr in least:
#     print(bg, score, ce, cr)