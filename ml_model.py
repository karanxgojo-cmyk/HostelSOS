from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Sample training data (you can expand later)
texts = [
    # Bathroom
    "Bathroom has no water",
    "Toilet is dirty",
    "Washroom smells bad",
    "No water in washroom",
    
    # Mess / Food
    "Food is bad in mess",
    "Mess food quality is poor",
    "Food tastes terrible",
    "Canteen food is bad",
    "Lunch is not good",
    "Dinner quality is poor",
    "Mess food sucks",
    
    # Academic
    "Teacher is not coming",
    "Lecture timing issue",
    "Class is cancelled",
    
    # Infrastructure
    "Fan is not working",
    "Light is broken",
    "AC not working",
    
    # Safety
    "Ragging in hostel",
    "Feeling unsafe",
    "Bullying in hostel"
]

labels = [
    "Bathroom & Hygiene",
    "Bathroom & Hygiene",
    "Bathroom & Hygiene",
    "Bathroom & Hygiene",

    "Mess & Food Quality",
    "Mess & Food Quality",
    "Mess & Food Quality",
    "Mess & Food Quality",
    "Mess & Food Quality",
    "Mess & Food Quality",
    "Mess & Food Quality",

    "Academic Issues",
    "Academic Issues",
    "Academic Issues",

    "Infrastructure/Maintenance",
    "Infrastructure/Maintenance",
    "Infrastructure/Maintenance",

    "Anti-Ragging & Safety",
    "Anti-Ragging & Safety",
    "Anti-Ragging & Safety"
]

# Vectorizer + Model
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)

# Prediction function
def classify_complaint(text):
    X_test = vectorizer.transform([text])
    prediction = model.predict(X_test)[0]
    confidence = max(model.predict_proba(X_test)[0])

    return prediction, round(confidence, 2)