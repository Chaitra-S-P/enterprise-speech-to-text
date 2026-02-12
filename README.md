# 🎤 Enterprise Speech-to-Text Utility

An **enterprise-grade Speech-to-Text application** built using **Python, Streamlit, and Azure OpenAI**.
This project demonstrates real-world AI integration patterns including audio processing, validation pipelines, confidence scoring, and a production-style UI.

---

## 🚀 Features

✅ Upload audio files (WAV, MP3, M4A)
✅ Live voice recording directly in the browser
✅ Azure AI powered transcription
✅ Enterprise transcript validation layer
✅ Confidence scoring system
✅ Clean modular architecture
✅ Streamlit enterprise UI

---

## 🧱 Project Structure

```
enterprise-speech-to-text/
│
├── app/
│   ├── speech_engine.py      # Azure transcription logic
│   ├── validator.py          # Validation + confidence scoring
│   ├── formatter.py
│   ├── input_handler.py
│   └── logger.py
│
├── data/                     # Local audio files (ignored in git)
├── ui.py                     # Streamlit UI
├── main.py                   # CLI test runner
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone https://github.com/Chaitra-S-P/enterprise-speech-to-text.git
cd enterprise-speech-to-text
```

### 2️⃣ Create Virtual Environment

```
python -m venv .venv
source .venv/bin/activate
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file:

```
AZURE_OPENAI_ENDPOINT=your_endpoint
AZURE_OPENAI_KEY=your_key
AZURE_OPENAI_VERSION=2024-02-01
AZURE_OPENAI_DEPLOYMENT=your_deployment_name
```

⚠️ Never commit `.env` to GitHub.

---

## ▶️ Run Application

### Streamlit UI

```
streamlit run ui.py
```

### CLI Test Mode

```
python main.py
```

---

## 🧠 Enterprise Architecture Flow

1. User uploads or records audio
2. Audio sent to Azure OpenAI for transcription
3. Transcript validated using internal rules
4. Confidence score calculated
5. Enterprise UI displays structured output

---

## 📊 Use Cases

* Enterprise voice logging
* Meeting transcription
* Internal tools automation
* AI productivity workflows

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Azure OpenAI
* audio-recorder-streamlit

---

## 👩‍💻 Author

Chaitra S
Enterprise AI Training Project

---

## 📜 License

This project is for educational and demonstration purposes.
