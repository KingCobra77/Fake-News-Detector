# 📰 Fake News Detector

A machine learning–based web application that classifies news articles as **Fake** or **Real** using classical Natural Language Processing (NLP) techniques.

This project demonstrates an end-to-end ML workflow, including text preprocessing, feature extraction, model training, and deployment using Flask.

---

## 🔍 Overview

The model learns linguistic patterns from labeled fake and real news datasets and uses those patterns to classify unseen news text.

⚠️ **Note:**  
This system does **not** verify factual correctness.  
It classifies news based on textual and stylistic patterns learned from the dataset.

---

## 🧠 Model Details

- **Task:** Fake vs Real News Classification  
- **Algorithm:** Logistic Regression  
- **Text Representation:** TF-IDF Vectorization  

---

## 🛠️ Technologies Used

- Python  
- Scikit-learn  
- Flask  
- HTML/CSS  

---

## ⚠️ Limitations

- Works best on formal news articles  
- May misclassify opinion or analytical writing  
- Predictions depend heavily on the training dataset  
- Not an AI-generated text detector  
