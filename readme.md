# 🎙️ Hindi Speech Assessment ASR API

A FastAPI-based Speech Assessment API that converts Hindi speech to text using OpenAI Whisper and evaluates pronunciation accuracy by comparing spoken text with expected text.

---

## 🚀 Features

- 🎤 Audio to text transcription (ASR)
- 🇮🇳 Hindi speech support
- 📊 Accuracy scoring using word comparison
- ⚡ FastAPI backend
- 🧠 Whisper model integration
- 📦 REST API endpoints with Swagger UI

---

## 🛠️ Tech Stack

- Python
- FastAPI
- OpenAI Whisper
- Torch (CPU)
- Jiwer (text accuracy scoring)
- Uvicorn

---

## 📂 Project Structure

```
speech-assessment-app/
├── main.py        # FastAPI app + ASR endpoint
├── scoring.py     # Accuracy scoring logic
├── README.md
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone repo

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd speech-assessment-app
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install fastapi uvicorn openai-whisper torch jiwer python-multipart
```

Install torch CPU build:

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

---

### 4️⃣ Install ffmpeg (required for Whisper)

Download and install ffmpeg and add it to PATH.

Check:

```bash
ffmpeg -version
```

---

## ▶️ Run the API server

```bash
uvicorn main:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

---

## 🧪 Test in Browser (Swagger UI)

Open:

```
http://127.0.0.1:8000/docs
```

Use `/assess` endpoint:

- Upload audio file
- Enter expected text
- Click Execute

---

## 📊 Sample Response

```json
{
  "expected": "दोस्तों सब बढ़िया, मैं भी बढ़िया, आप सब कैसे हो?",
  "spoken": "दोस्तों सब बढ़िया, मैं बढ़िया, आप सब कैसे हो",
  "score": {
    "accuracy_percent": 72.7,
    "word_errors": 1,
    "missing_words": 1,
    "extra_words": 0
  }
}

```

---

## 📌 Future Improvements

- Better Hindi accuracy tuning
- Phoneme level scoring
- Frontend UI
- Deployment on cloud

---

## 👤 Author

1) Rajiv Rawat  
Data / ML Enthusiast

2) Kunal Dargan
Sr. Data Scientist