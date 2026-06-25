import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#Data
hours = np.array([1,2,3,4,5]).reshape(-1, 1)
marks = np.array([50, 55, 65 , 70, 80])

#Model
Model = LinearRegression()
Model.fit(hours, marks)

#Prediction
predicted_marks = Model.predict([[6]])
print("Predicted Marks for 6 Hours study:", predicted_marks[0])
