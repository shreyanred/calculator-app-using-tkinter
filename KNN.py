from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

#load darasets
iris = load_iris()

X = iris.data
y = iris.target

#train test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

#Model
model = KNeighborsClassifier()
model.fit(X_train, y_train)

#Accuracy
accuracy = model.score(X_test, y_test)
print("Accuracy:", accuracy)
