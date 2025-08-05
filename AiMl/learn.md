# AI

AI is the ability of machines to simulate human intelligence. 
It's a broad field that includes:
- Machine Learning (ML): Learning patterns from data without being explicitly programmed.
- Deep Learning (DL): Using neural networks with multiple layers to solve complex problems.
- Natural Language Processing (NLP): Enabling machines to understand and generate human language.
- Computer Vision: Teaching machines to “see” and analyze images or video.

### 1. Understand AI vs ML vs DL
- AI = General concept of intelligent machines
- ML = Subfield that focuses on algorithms that learn from data
- DL = Subfield of ML using deep neural networks

Example: 

AI → Self-driving car

ML → Predicting traffic

DL → Recognizing street signs from images

## ML

ML is a subset of AI where algorithms learn from data to improve performance over time — without being explicitly programmed.
ML Types:

### Supervised :
Learns from labeled data -> Email spam detection 
### Unsupervised :
Finds patterns in unlabeled data -> Customer segmentation 
### Reinforcement :
Learns by trial and error via rewards -> Game playing (like chess AI) 

## Key Concepts You Should Know

- Dataset: Collection of data used to train models
- Features: Input variables (e.g. age, salary)
- Labels: Output variables (e.g. yes/no, price)
- Model: Algorithm that learns from the data
- Training vs Testing: Train on one set, test on unseen data
- Accuracy: % of correct predictions
- Overfitting: Model memorizes training data, fails on new data
- Loss Function: How bad the prediction was — used for improvement

## 🔍 Real Life Examples of AI Models in Use
- Netflix: Recommends shows based on your viewing history
- Spotify: Suggests songs using clustering and similarity scores
- Google Maps: Predicts traffic using historical + live data
- Healthcare: Detects cancer in scans using deep learning

## Supervised Learning Models

### Linear Regression
Used for predicting continuous numeric values like price, temperature, or exam scores. It fits a straight line between inputs (features) and outputs (labels). It’s essential for baseline predictions and easy to interpret. You improve its performance by removing outliers and scaling features.

Used for predicting continuous values like price, temperature, or exam scores.

📌 Example: Predicting house prices based on square footage, location, and number of bedrooms.

```
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train) 
```
### Logistic Regression
This is used for binary classification tasks such as spam detection or disease diagnosis. It outputs probabilities using a sigmoid function. Its importance lies in being a reliable, interpretable starting point for classification problems. You can tune thresholds and balance precision and recall for better accuracy.

Used for binary classification — spam detection, medical diagnosis, etc.

📌 Example: Predicting whether a bank customer will default on a loan (Yes/No).

```
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(X_train, y_train)
```
### Decision Tree
A tree-based model that splits data into branches based on conditions. It’s great for making transparent decisions, like approving loans. While it's easy to explain, it can overfit — so pruning and limiting depth are key to performance.

Splits data using yes/no conditions into branches.

📌 Example: Determining loan approval based on income, credit score, and existing debt.
```
from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier()
model.fit(X_train, y_train)
```
### Random Forest
An ensemble model made of multiple decision trees. It’s highly accurate and resistant to noise, making it great for tasks like fraud detection or risk analysis. You can enhance it by tuning the number of trees and choosing important features.

An ensemble of decision trees for stronger predictions.

📌 Example: Classifying whether a transaction is fraudulent using dozens of features.
```
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)
```
### Support Vector Machine (SVM)
Ideal for classification problems involving text, images, or high-dimensional data. It separates classes by creating the optimal boundary (hyperplane). It performs best when you carefully choose the kernel function and scale your features.

Draws an optimal boundary between classes.

📌 Example: Classifying handwritten digits (e.g., from MNIST dataset).
```
from sklearn.svm import SVC
model = SVC(kernel='linear')
model.fit(X_train, y_train)
```
### K-Nearest Neighbors (KNN)
Classifies data points based on similarity to its neighbors. No training phase makes it simple but slower on large datasets. Good for diagnostic tasks or recommendation systems. You optimize KNN by choosing the right number of neighbors and normalizing features.

Classifies based on similarity to nearby samples.

📌 Example: Recommending movies based on users with similar watch history.
```
from sklearn.neighbors import KNeighborsClassifier
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)
```
## Unsupervised Learning Models

### K-Means Clustering
Groups unlabeled data into clusters based on similarity. Common in customer segmentation or image compression. It’s simple yet effective — choosing the right number of clusters using the elbow method is vital for good performance.

Groups similar data points together.

📌 Example: Segmenting customers into market groups based on behavior.
```
from sklearn.cluster import KMeans
model = KMeans(n_clusters=3)
model.fit(X)
```
### DBSCAN (Density-Based Spatial Clustering)
Detects clusters based on data density and identifies outliers. Useful in anomaly detection or spatial analysis. You get the best results by adjusting the distance threshold and minimum point settings.

Finds clusters based on data density — good at detecting outliers.

📌 Example: Detecting unusual network activity for security threats.
```
from sklearn.cluster import DBSCAN
model = DBSCAN(eps=0.5, min_samples=5)
model.fit(X)
```
### Hierarchical Clustering
Creates a nested series of clusters, often visualized as a dendrogram. It’s valuable in scientific fields like genomics or taxonomy. Deciding on a linkage strategy and interpreting cluster distances makes it powerful.

Builds a tree of nested clusters.

📌 Example: Organizing genes based on similarity in expression data.
```
from scipy.cluster.hierarchy import linkage, dendrogram
linkage_matrix = linkage(X, method='ward')
```

## 🤖 Reinforcement Learning Models

### Q-Learning
Teaches agents optimal actions in an environment by maintaining a table of Q-values. Useful for simple games or grid environments. You tune exploration rate and discount factors for smart behavior.
