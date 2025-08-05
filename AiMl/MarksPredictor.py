import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Create a dataset
data = {
    'Hours Studied': [1, 2, 3, 4, 5, 6],
    'Exam Score': [45, 50, 55, 60, 65, 70]
}
df = pd.DataFrame(data)

# Visualize the data
plt.scatter(df['Hours Studied'], df['Exam Score'], color='blue')
plt.title('Hours vs Score')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
plt.grid(True)
plt.show()

# Train a Model
X = df[['Hours Studied']]  # Features
y = df['Exam Score']       # Labels

model = LinearRegression()  # Supervised Learning Model
model.fit(X, y)

# Make a Prediction
hours = int(input("Student is studying for how many hours? "))
# Use matching feature name in prediction
predicted_score = model.predict(pd.DataFrame({'Hours Studied': [hours]}))
print(f"Predicted Score for {hours} hours studied: {predicted_score[0]:.2f}")
