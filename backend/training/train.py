import pandas as pd
import joblib
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report

def clean_text(s):
    if s == None:
        return ""
    s = s.lower()

    s = re.sub(r"\W"," ",s)
    s = re.sub(r"\s+"," ",s)

    return s.strip()

real = pd.read_csv("data/raw/True.csv")
fake = pd.read_csv("data/raw/Fake.csv")

real["label"] = 1
fake["label"] = 0

final = pd.concat([real,fake],ignore_index=True)
shuffled_final = final.sample(frac=1).reset_index(drop=True)

shuffled_final["text"] = shuffled_final["text"].apply(clean_text)

shuffled_final.to_csv("data/processed/Final.csv", index=False)

x = shuffled_final["text"]
y = shuffled_final["label"]

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)

vectorization = TfidfVectorizer()
train_data = vectorization.fit_transform(x_train)
test_data = vectorization.transform(x_test)

log_reg = LogisticRegression()
log_reg.fit(train_data,y_train)
log_pred = log_reg.predict(test_data)

model = log_reg
vectorizer = vectorization
joblib.dump(model,"model/model.pkl")
joblib.dump(vectorizer,"model/vectorizer.pkl")