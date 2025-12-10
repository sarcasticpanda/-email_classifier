# Email Classifier - Project Overview

## 🎯 Project Purpose
An AI-powered email classification system that automatically categorizes emails into:
- **Urgent** - Requires immediate attention
- **HR** - Human resources related
- **Financial** - Invoices, payments, transactions
- **General** - Regular correspondence

## 🏗️ Architecture

### Frontend (React + Three.js)
- **Location**: `frontend/`
- **Tech Stack**: React 18, Three.js, React Three Fiber, React Router
- **Features**:
  - 3D Solar System Interactive UI
  - User Authentication (Register/Login)
  - Email Dashboard with filtering
  - Gmail IMAP Configuration
  - Real-time notifications

### Backend (FastAPI)
- **Location**: `backend/`
- **Tech Stack**: Python FastAPI, Motor (MongoDB), JWT Authentication
- **Features**:
  - RESTful API
  - Gmail IMAP Email Fetching
  - ML-based Email Classification
  - User Management
  - Email Storage & Retrieval

### Machine Learning Model
- **Files**: `model.pkl`, `tfidf.pkl`
- **Algorithm**: TF-IDF + Naive Bayes Classifier
- **Training**: Pre-trained on email patterns
- **Categories**: 4 classes with confidence scores

### Database (MongoDB)
- **Collections**:
  - `users` - User accounts and credentials
  - `emails` - Fetched and classified emails
  - `notifications` - Urgent email alerts

## 📁 Project Structure

```
email_classifier-main/
├── backend/
│   ├── main.py                 # FastAPI app entry point
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Configuration (MongoDB, secrets)
│   ├── model/
│   │   ├── classifier.py       # ML classification logic
│   │   └── __init__.py
│   └── services/
│       ├── email_service.py    # IMAP email fetching
│       └── __init__.py
├── frontend/
│   ├── package.json            # Node dependencies
│   ├── .env                    # API URL configuration
│   ├── src/
│   │   ├── App.js              # Main React component
│   │   ├── index.js            # Entry point
│   │   ├── pages/
│   │   │   ├── IntroPage.js    # 3D Landing page
│   │   │   ├── LoginPage.js    # Authentication
│   │   │   └── Dashboard.js    # Email management
│   │   └── services/
│   │       └── api.js          # API calls
│   └── build/                  # Production build (generated)
├── model.pkl                   # Trained classifier model
├── tfidf.pkl                   # TF-IDF vectorizer
└── email_classifier_model.ipynb # Model training notebook

```

## 🚀 How to Run

### Prerequisites
- Python 3.8+
- Node.js 14+
- MongoDB (local or Atlas)

### Quick Start

**1. Start Backend:**
```bash
cd backend
.\venv\Scripts\activate
python -m uvicorn main:app --reload --port 8000
```

**2. Start Frontend:**
```bash
cd frontend\build
python -m http.server 3000
```

**3. Access Application:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 🔑 Key Features Explained

### 1. Email Classification
- Fetches emails via Gmail IMAP
- Combines subject + body text
- Vectorizes using TF-IDF (pre-trained)
- Classifies with Naive Bayes model
- Returns category + confidence score

### 2. User Authentication
- JWT token-based authentication
- Password hashing with bcrypt
- Secure session management

### 3. IMAP Integration
- Connects to Gmail via IMAP SSL
- Requires App Password (not regular password)
- Fetches up to 50 most recent emails
- Stores email metadata and body

### 4. 3D Interactive UI
- Built with Three.js and React Three Fiber
- Solar system theme with clickable planets
- Smooth animations and hover effects
- Modern, engaging user experience

## 📊 API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login and get token

### Email Management
- `GET /api/emails` - Get all classified emails
- `POST /api/imap/setup` - Configure Gmail IMAP
- `POST /api/imap/sync` - Fetch and classify emails

### User
- `GET /api/user/me` - Get current user info
- `GET /api/notifications` - Get urgent email notifications

## 🧠 ML Model Details

**Training Data:**
- Sample emails for each category
- Text preprocessing (lowercase, tokenization)
- Feature extraction with TF-IDF

**Model Pipeline:**
1. TF-IDF Vectorization (1000 features, 1-2 ngrams)
2. Multinomial Naive Bayes (alpha=0.1)
3. Confidence score calculation

**Performance:**
- Works on subject + body combined
- Returns category with confidence percentage
- Fallback to "general" if uncertain

## 🔧 Configuration Files

### `backend/.env`
```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=email_classifier
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### `frontend/.env`
```env
REACT_APP_API_URL=http://localhost:8000
```

## 🎓 For Your Presentation

### Key Points to Mention:

1. **Problem Solved**: Manual email sorting is time-consuming; this automates it using AI

2. **Technology Stack**: Modern full-stack with React, FastAPI, MongoDB, and ML

3. **User Flow**:
   - User registers → Logs in → Connects Gmail → Syncs emails → Views classified results

4. **ML Approach**: Supervised learning with pre-trained TF-IDF + Naive Bayes

5. **Scalability**: Can handle multiple users, async operations, production-ready

6. **Security**: JWT auth, password hashing, environment variables for secrets

### Demo Steps:
1. Show the 3D landing page
2. Register a new account
3. Login to dashboard
4. Configure Gmail IMAP (explain App Password)
5. Sync emails and show classification results
6. Explain confidence scores
7. Show urgent notifications

## 🐛 Common Issues & Solutions

**Issue**: Frontend blank page
- **Solution**: Using production build with Python server

**Issue**: IMAP authentication fails
- **Solution**: Use Gmail App Password, not regular password

**Issue**: MongoDB connection error
- **Solution**: Ensure MongoDB service is running

**Issue**: Classification not working
- **Solution**: Model files (model.pkl, tfidf.pkl) must be in root directory

## 📚 Technologies Used

- **Frontend**: React, Three.js, React Router, Axios
- **Backend**: FastAPI, Motor, PyMongo, Uvicorn
- **ML**: Scikit-learn, Joblib, TF-IDF, Naive Bayes
- **Database**: MongoDB
- **Security**: JWT, bcrypt, python-jose
- **Email**: imaplib (Python IMAP client)

## 🎯 Future Enhancements

1. Add more email categories
2. Retrain model with larger dataset
3. Add email response suggestions
4. Implement email search and filters
5. Add analytics dashboard
6. Support multiple email providers
7. Mobile app version

---

**Good luck with your presentation! 🚀**
