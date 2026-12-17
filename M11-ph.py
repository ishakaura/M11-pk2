
# Data Classification using Machine Learning

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

# Load dataset
iris = load_iris()

# Input data
X = iris.data

# Output labels
y = iris.target

# Create classification model
model = DecisionTreeClassifier()

# Train the model
model.fit(X, y)

# Take user input
sl = float(input("Enter Sepal Length: "))
sw = float(input("Enter Sepal Width: "))
pl = float(input("Enter Petal Length: "))
pw = float(input("Enter Petal Width: "))

# Predict flower category
prediction = model.predict([[sl, sw, pl, pw]])

print("Predicted Flower:", iris.target_names[prediction[0]])
