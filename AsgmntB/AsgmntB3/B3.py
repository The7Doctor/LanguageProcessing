#build baseline character unigram model (bag of chrars)
# learn the weights for a russian language predictor
#linear_regression and np.matmul

import re
import string
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

#local variables
filename = 'surnames-dev.csv'
testFile = 'surnames-test.csv'

alphabet = string.ascii_lowercase
global TP, TN, FP, FN 


#methods to vectorize the data
def csv_data(filename):
    f = open(filename, 'r', encoding='utf-8')

    names, nationalities = np.loadtxt(f, delimiter=',', usecols=(0,1), dtype=str).T
    f.close()
    return names, nationalities

def vectorize_russian_nations(nationalities):
    allNations = np.array(nationalities)
    result = np.zeros(len(allNations), dtype=int)
    for i, nation in enumerate(allNations):
        if nation.lower() == 'russian':
            result[i] = 1
        else:
            result[i] = 0
    return result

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

def create_dataFrame(names, nationalities):
    data = {'names': names, 'nationalities': nationalities}
    df = pd.DataFrame(data, columns=['names', 'nationalities'])
    return df

#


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


def find_misclassified(model, names, y_true, x_vectors):
    predictions = model.predict(x_vectors)
    predictions_binary = (predictions >= 0.5).astype(int)
    
    # Non-Russian misclassified as Russian (FP)
    false_positives = np.where((predictions_binary == 1) & (y_true == 0))[0]
    non_russian_as_russian = names[false_positives[0]] if len(false_positives) > 0 else None
    
    # Russian misclassified as non-Russian (FN)
    false_negatives = np.where((predictions_binary == 0) & (y_true == 1))[0]
    russian_as_non_russian = names[false_negatives[0]] if len(false_negatives) > 0 else None
    
    return non_russian_as_russian, russian_as_non_russian

#linear regression model to predict russian

def createLinearRegressionModel(x, y): 
    model = LinearRegression()
    model.fit(x, y)
    return model

#Main code

train_names, train_nats = csv_data(filename)
y_train = vectorize_russian_nations(train_nats)
x_train = vectorize_unigram_names(train_names)
model = createLinearRegressionModel(x_train, y_train)
train_acc, train_prec, train_rec = evaluate_model(model, x_train, y_train)

print("TRAIN RESULTS")
print(f"Accuracy : {train_acc:.4f}")
print(f"Precision: {train_prec:.4f}")
print(f"Recall   : {train_rec:.4f}")

print("\n" + "=" * 60)

# Test data
test_names, test_nats = csv_data(testFile)
y_test = vectorize_russian_nations(test_nats)
x_test = vectorize_unigram_names(test_names)

test_acc, test_prec, test_rec = evaluate_model(model, x_test, y_test)

print("TEST RESULTS")
print(f"Accuracy : {test_acc:.4f}")
print(f"Precision: {test_prec:.4f}")
print(f"Recall   : {test_rec:.4f}")

#  inspect learned weights
print("\nTop learned character weights:")
for ch, w in sorted(zip(alphabet, model.coef_), key=lambda x: -x[1]):
    print(f"{ch}: {w:.4f}")



non_russian_fp, russian_fn = find_misclassified(model, test_names, y_test, x_test)

print("\nMISCLASSIFICATION EXAMPLES:")
if non_russian_fp:
    print(f"Non-Russian misclassified as Russian: {non_russian_fp}")
if russian_fn:
    print(f"Russian misclassified as non-Russian: {russian_fn}")

plot_scores(model, x_train, y_train, threshold=0.5,
            title="Training set scores")



