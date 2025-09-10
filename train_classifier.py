import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib
from preprocess import clean_text

# Load data
data = pd.read_csv('/home/oem/email_prioritizer/email.csv')

# Clean text
data['text'] = data['subject'] + ' ' + data['body']
data['text'] = data['text'].apply(clean_text)

X = data['text']
y = data['category']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Pipeline: TF-IDF + Logistic Regression
model = Pipeline([
    ('tfidf', TfidfVectorizer(max_features=1000)),
    ('clf', LogisticRegression())
])

model.fit(X_train, y_train)

print("Model accuracy:", model.score(X_test, y_test))

# Save the model
joblib.dump(model, 'email_classifier.pkl')
