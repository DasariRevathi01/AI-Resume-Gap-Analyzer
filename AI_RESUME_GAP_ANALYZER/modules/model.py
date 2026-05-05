import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("dataset/jobs_dataset.csv")

# Features and labels
X = data["skills"]
y = data["job_role"]

# Convert text to numbers
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_vectorized, y)

# Prediction function
def predict_job_role(resume_text):
    resume_vector = vectorizer.transform([resume_text])
    prediction = model.predict(resume_vector)
    return prediction[0]
if __name__ == "__main__":
    test_resume = "I have experience in python, machine learning, data analysis and SQL"
    result = predict_job_role(test_resume)
    print("Predicted Role:", result)