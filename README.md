# 🚨 HostelSOS

### AI-Powered Hostel Complaint Management System

HostelSOS is a smart hostel complaint management platform that allows students to report hostel-related problems, automatically classify complaints using Machine Learning, route them to the appropriate department, and track their resolution status.

The system combines a **Streamlit frontend**, **FastAPI backend**, **SQLite database**, and an **ML-based complaint classification system** to make hostel issue reporting faster, more organized, and easier to track.

---

## ✨ Features

### 📝 Submit Complaints

Students can submit hostel complaints by providing their name and describing the issue.

Complaints can cover areas such as:

* 🚿 Bathroom & Hygiene
* 🍽️ Mess & Food Quality
* 🎓 Academic Issues
* 🔧 Infrastructure & Maintenance
* 🛡️ Anti-Ragging & Safety
* 📌 Other Issues

### 🤖 AI-Based Complaint Classification

HostelSOS automatically analyzes the complaint description and predicts its category using a Machine Learning model.

The current ML pipeline uses:

* TF-IDF Vectorization
* Logistic Regression
* Confidence scoring

A keyword-based fallback mechanism is also used when the ML confidence is low.

### 🏢 Automatic Department Routing

After classification, the complaint is automatically assigned to a relevant department.

| Complaint Category         | Assigned Department      |
| -------------------------- | ------------------------ |
| Bathroom & Hygiene         | Maintenance / Sanitation |
| Mess & Food Quality        | Food Department          |
| Academic Issues            | Academic Office          |
| Infrastructure/Maintenance | Maintenance              |
| Anti-Ragging & Safety      | Security                 |
| Other                      | General Admin            |

### 🎤 Voice Complaint Input

Students can use voice input to describe their problem.

HostelSOS uses **OpenAI Whisper** for speech-to-text conversion, allowing users to report issues without typing the entire complaint manually.

### 🔎 Complaint Tracking

Every complaint receives a unique tracking ID such as:

```text
CMP20260001
```

Students can use the tracking ID to check:

* Complaint description
* Category
* Assigned department
* Current status
* AI confidence
* Resolution message

### 📊 Complaint Status

Complaints move through three main stages:

```text
Submitted → In Progress → Resolved
```

Administrators can update the status and add a resolution message.

### 🛠️ Admin Dashboard

The admin dashboard allows administrators to:

* View submitted complaints
* Review complaint categories
* Check assigned departments
* Update complaint status
* Add resolution information
* Monitor complaint activity

### 🌙 Modern UI

The Streamlit interface includes:

* Dark/light mode
* Responsive dashboard
* Complaint cards
* Status badges
* Category indicators
* Complaint timeline
* AI confidence display

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────┐
                    │      Student         │
                    │   Streamlit Frontend │
                    └──────────┬───────────┘
                               │
                               │ HTTP Requests
                               ▼
                    ┌──────────────────────┐
                    │    FastAPI Backend   │
                    │      main.py         │
                    └──────────┬───────────┘
                               │
                 ┌─────────────┼─────────────┐
                 │             │             │
                 ▼             ▼             ▼
          ┌────────────┐ ┌────────────┐ ┌─────────────┐
          │ ML Model   │ │  SQLite DB │ │ Email Alert │
          │ ml_model.py│ │ complaints │ │   System    │
          └────────────┘ └────────────┘ └─────────────┘
                 │
                 ▼
          Complaint Category
                 │
                 ▼
          Department Routing
```

---

## 🧠 Machine Learning Pipeline

The complaint classification model is implemented in `ml_model.py`.

The current pipeline works as follows:

```text
Complaint Description
        ↓
TF-IDF Vectorization
        ↓
Logistic Regression
        ↓
Predicted Category
        ↓
Confidence Score
        ↓
Department Assignment
```

The model currently contains sample training data for categories including bathroom issues, food/mess problems, academic issues, infrastructure problems, and safety/ragging complaints.

> The current model is a lightweight prototype classifier trained on a small manually defined dataset. For production deployment, the training dataset should be expanded substantially and evaluated using proper validation/test data.

---

## 🛠️ Tech Stack

### Frontend

* Python
* Streamlit
* HTML/CSS
* Custom SVG icons

### Backend

* Python
* FastAPI
* Uvicorn
* Pydantic

### Database

* SQLite
* SQLAlchemy

### Machine Learning

* Scikit-learn
* TF-IDF Vectorizer
* Logistic Regression

### Speech Recognition

* OpenAI Whisper

### Communication

* SMTP / Gmail for email notifications

### HTTP Communication

* Requests

---

## 📁 Project Structure

```text
HostelSOS/
│
├── .devcontainer/
│   └── ...
│
├── app6.py
│   └── Streamlit frontend
│
├── main.py
│   └── FastAPI backend
│
├── ml_model.py
│   └── Complaint classification model
│
├── requirements.txt
│   └── Python dependencies
│
└── README.md
    └── Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/karanxgojo-cmyk/HostelSOS.git
cd HostelSOS
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Backend

```bash
uvicorn main:app --reload --port 8000
```

The backend will be available at:

```text
http://localhost:8000
```

FastAPI also provides interactive API documentation at:

```text
http://localhost:8000/docs
```

### 5. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app6.py
```

The Streamlit application will normally be available at:

```text
http://localhost:8501
```

---

## ⚙️ Configuration

The Streamlit frontend currently communicates with a deployed backend through the `API_URL` variable in `app6.py`.

For local development, change:

```python
API_URL = "https://hostelsos.onrender.com"
```

to:

```python
API_URL = "http://localhost:8000"
```

This allows the Streamlit frontend to communicate with your locally running FastAPI server.

---

## 🔌 API Endpoints

### Submit Complaint

```http
POST /complaints
```

Example request:

```json
{
  "student_name": "Rahul",
  "description": "The fan in room 204 is not working"
}
```

The backend automatically:

1. Receives the complaint
2. Classifies the issue
3. Calculates confidence
4. Assigns a department
5. Generates a complaint ID
6. Stores the complaint in SQLite
7. Sends an email notification

---

### Get All Complaints

```http
GET /complaints
```

Returns all stored complaints.

---

### Update Complaint Status

```http
PUT /complaints/{complaint_id}/status
```

Example:

```json
{
  "status": "Resolved",
  "resolution": "The fan was repaired and tested successfully."
}
```

---

## 📋 Complaint Lifecycle

```text
Student submits complaint
          ↓
AI classifies complaint
          ↓
Confidence evaluated
          ↓
Department selected
          ↓
Complaint stored in database
          ↓
Tracking ID generated
          ↓
Admin reviews complaint
          ↓
Status → In Progress
          ↓
Issue resolved
          ↓
Status → Resolved
          ↓
Resolution displayed to student
```

---

## 🔐 Security Considerations

HostelSOS is currently a prototype and should not be deployed to production without additional security improvements.

Before production deployment, implement:

* Environment variables for secrets
* Authentication and authorization
* Admin authentication
* Proper database access controls
* Input validation and sanitization
* Rate limiting
* HTTPS
* Secure email credentials
* CORS configuration
* Protection against unauthorized complaint access
* Production-grade database configuration

### ⚠️ Important

Never commit passwords, API keys, tokens, or email app passwords to GitHub.

Use environment variables instead:

```env
EMAIL_ADDRESS=your-email@example.com
EMAIL_APP_PASSWORD=your-app-password
```

Then load them using environment variables in Python.

If credentials have already been pushed to a public repository, **rotating/revoking them is not optional**. Removing them from the latest commit does not make an exposed credential safe.

---

## 🔮 Future Improvements

Potential improvements for future versions include:

* 📱 Dedicated Android/iOS application
* 🔐 Student and admin authentication
* 👤 Anonymous complaint mode
* 📸 Image-based complaint classification
* 🌐 Multi-language support
* 📈 Analytics dashboard
* 🔔 Push notifications
* 📧 Student email notifications
* 🧠 Larger and better-trained ML dataset
* 📊 ML performance evaluation
* 🔍 Advanced complaint search and filtering
* 🏫 Multi-hostel / multi-campus support
* 📑 Complaint history for individual students
* 🛡️ Enhanced privacy and access controls
* ☁️ Production database such as PostgreSQL
* 🐳 Docker deployment
* ⚡ Background task processing

---

## 🎯 Project Goal

The goal of HostelSOS is to create a transparent and efficient system for managing hostel complaints.

Instead of relying on informal communication or manually tracking complaints, the platform provides a structured workflow:

```text
Report → Classify → Assign → Track → Resolve
```

This helps students communicate problems clearly while giving hostel administrators a centralized way to manage and resolve them.

---

## 👨‍💻 Contributors

**HostelSOS**

Developed as an academic/software project focused on combining:

* Web development
* REST APIs
* Machine Learning
* Speech Recognition
* Database Management
* User Interface Design

---

## 📄 License

This project is currently provided for educational and development purposes.

If you intend to use or distribute the project commercially, add an appropriate open-source or proprietary license to the repository.

---

## ⭐ Support

If you find HostelSOS useful, consider giving the repository a ⭐ on GitHub and contributing improvements.
