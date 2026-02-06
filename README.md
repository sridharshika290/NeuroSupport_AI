# NeuroSupport AI

## Autonomous Customer Intelligence & Ticket Intelligence Engine

NeuroSupport AI is an advanced NLP-driven customer support analytics platform that transforms raw, unstructured support tickets into actionable business intelligence using Artificial Intelligence and Natural Language Processing.

This system cleans, analyzes, annotates, and predicts customer behaviour from support tickets in real time, enabling intelligent automation and data-driven decision-making for modern SaaS companies.

---

# 🚀 Key Features

### 🔹 Intelligent Text Cleaning Pipeline

* Noise removal
* Spelling correction
* Stopword removal
* Lemmatization
* Tokenization

### 🔹 NLP Entity & Insight Extraction

* Named Entity Recognition (spaCy)
* Customer sentiment detection
* Urgency detection
* Ticket categorization
* Complaint pattern analysis

### 🔹 AI Prediction Modules

* Escalation risk prediction
* Customer churn probability detection
* AI-generated support replies
* Ticket priority classification

### 🔹 Executive Intelligence Dashboard

* Sentiment analytics
* Urgency distribution
* Ticket category analysis
* Escalation risk visualization
* Complaint density heatmap
* Live ticket stream simulation

### 🔹 Ask NeuroSupport AI Panel

Query system like:

```
show urgent tickets
show angry customers
show churn risk
```

### 🔹 Dataset Annotation Engine

Automatically generates AI-ready dataset with:

* cleaned text
* entities
* sentiment
* urgency
* category
* escalation risk
* churn risk

Export for ML training and research.

---

# 🏗️ System Architecture

```
Raw Support Tickets (CSV)
        ↓
Text Cleaning & Preprocessing
        ↓
NLP Intelligence Engine
        ↓
Entity Recognition + Sentiment
        ↓
Urgency + Category Classification
        ↓
Churn & Escalation Prediction
        ↓
AI Auto Reply Generator
        ↓
Executive Analytics Dashboard
        ↓
Annotated Dataset Export
```

---

# 💻 Tech Stack

### Programming & Backend

* Python
* Flask

### NLP & AI

* spaCy
* NLTK
* TextBlob
* Scikit-learn

### Data Processing

* Pandas

### Visualization

* Plotly

### Frontend

* HTML/CSS (Bloomberg-style UI)

---

# 📊 Example Use Cases

* Automating customer support analysis
* Identifying high-risk customers
* Predicting customer churn
* Detecting urgent complaints
* Generating AI-ready training datasets
* Customer experience analytics
* SaaS support intelligence

---

# ⚙️ Installation & Setup

### 1. Clone repository

```
git clone https://github.com/yourusername/NeuroSupport_AI.git
cd NeuroSupport_AI
```

### 2. Install dependencies

```
pip install flask pandas spacy nltk textblob scikit-learn plotly
python -m spacy download en_core_web_sm
```

### 3. Download stopwords (run once)

```
python
import nltk
nltk.download('stopwords')
exit()
```

### 4. Run application

```
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

Upload ticket dataset → View dashboard.

---

# 📁 Dataset Format

CSV file with column:

```
text
```

Example:

```
text
"My payment failed and money deducted"
"I want refund immediately"
"App crashing after update"
```

---

# 🧪 Future Enhancements

* Deep learning ticket classification (LSTM/BERT)
* Real-time email integration
* Multi-language support
* Voice-to-ticket analysis
* Cloud deployment
* Enterprise SaaS integration

---

# 🏆 Project Highlights

* Converts unstructured support tickets into structured intelligence
* Predicts customer behaviour and escalation risk
* Generates AI-ready annotated datasets
* Provides executive-level analytics dashboard
* Demonstrates real-world NLP + AI pipeline

---

# 👨‍💻 Author
Sidharshika S
Developed as an advanced AI/NLP project for intelligent customer support analytics and automation.

---

# ⭐ If you like this project
Star ⭐ the repo and share feedback.
