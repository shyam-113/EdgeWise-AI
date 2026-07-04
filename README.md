# 🤖 EdgeWise AI
### Explainable Edge AI Platform for Predictive Maintenance of Industrial Machines

## 📌 Overview

EdgeWise AI is an intelligent predictive maintenance system that uses Machine Learning and Edge AI concepts to predict industrial machine failures before they occur.

The system analyzes machine sensor data and provides:

- Machine Failure Prediction
- Health Score
- Failure Probability
- Remaining Useful Life (RUL)
- Explainable AI
- AI Maintenance Recommendations
- Prediction History

This project was developed for the **Tata Technologies InnoVent 2026 Hackathon**.

---

# 🚀 Features

✅ Predict Machine Failure

✅ Machine Health Score

✅ Remaining Useful Life (RUL)

✅ Explainable AI

✅ AI Maintenance Assistant

✅ FastAPI REST API

✅ Interactive Streamlit Dashboard

✅ SQLite Prediction History

---

# 🏗 System Architecture

```
Industrial Machine
        │
        ▼
Sensor Data Collection
        │
        ▼
Data Preprocessing
        │
        ▼
Edge AI Prediction Engine
(Random Forest)
        │
        ▼
Machine Health Analysis
        │
        ▼
Explainable AI
        │
        ▼
AI Maintenance Assistant
        │
        ▼
SQLite Database
        │
        ▼
FastAPI Backend
        │
        ▼
Streamlit Dashboard
```

---

# 🔄 Workflow

```
User Input
     │
     ▼
FastAPI Backend
     │
     ▼
Random Forest Model
     │
     ▼
Prediction
     │
     ▼
Health Score
Failure Probability
Risk Level
Remaining Useful Life
     │
     ▼
Explainable AI
     │
     ▼
Maintenance Recommendation
     │
     ▼
SQLite Database
     │
     ▼
Dashboard
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Scikit-learn | Machine Learning |
| Random Forest | Failure Prediction |
| FastAPI | Backend API |
| Streamlit | Dashboard |
| SQLite | Database |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Joblib | Model Storage |

---

# 📂 Project Structure

```
EdgeWise-AI
│
├── app
│   ├── main.py
│   ├── predict.py
│   ├── explain.py
│   ├── assistant.py
│   ├── database.py
│
├── dashboard
│   └── dashboard.py
│
├── dataset
│   └── ai4i2020.csv
│
├── model
│   ├── train_model.py
│   ├── model.pkl
│   └── scaler.pkl
│
├── static
│
├── README.md
├── requirements.txt
```

---

# 📊 Model Performance

Model Accuracy:

**98.40%**

---

# 💻 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/EdgeWise-AI.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

Run Dashboard

```bash
python -m streamlit run dashboard/dashboard.py
```

---

# 📸 Screenshots

Dashboard

Prediction Result

Prediction History

AI Maintenance Assistant

(Add screenshots here.)

---

# 🔮 Future Scope

- IoT Sensor Integration
- Raspberry Pi Deployment
- Cloud Synchronization
- Mobile Application
- Email/SMS Alerts
- Deep Learning Models

---

# 👨‍💻 Developer

**Shyam D**

Electrical and Electronics Engineering

RMK Engineering College

---

# 📜 License

This project is developed for educational and research purposes.