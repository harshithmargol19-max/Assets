import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score


data = pd.read_csv("data.csv")


print("Output:")
print(data.iloc[:, :-1].head())


X = data.iloc[:, :-1]
y = data.iloc[:, -1]


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.10
)


classifier = KNeighborsClassifier(n_neighbors=5)


classifier.fit(X_train, y_train)


y_pred = classifier.predict(X_test)


print("\nOriginal Label        Predicted Label        Correct/Wrong")
print("-" * 55)

for original, predicted in zip(y_test, y_pred):

    if original == predicted:
        result = "Correct"
    else:
        result = "Wrong"

    print(f"{original:<20} {predicted:<20} {result}")


print("\n" + "-" * 55)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


print("\n" + "-" * 55)
print("\nClassification Report:")
print(classification_report(y_test, y_pred))


accuracy = accuracy_score(y_test, y_pred)

print("\n" + "-" * 55)
print("\nAccuracy of the classifier is", round(accuracy, 2))

