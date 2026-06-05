# 🩺 AI Skin Disease Detection & Medical Assistant

A deep learning + generative AI based medical assistant for **skin disease detection and consultation**.

This project combines:

* **CNN (EfficientNet)** for skin disease prediction from images
* **RAG (Retrieval-Augmented Generation)** for disease-related question answering
* **FastAPI** for backend API development
* **HTML, CSS, JavaScript** for frontend
* **ChromaDB** for medical knowledge retrieval
* **Groq LLM** for fast AI responses

---

# 🚀 Features

✅ Skin disease prediction using uploaded image
✅ One-time image upload
✅ Multiple follow-up questions without re-uploading image
✅ AI medical consultation system
✅ Short and clean medical responses
✅ Session-based consultation history
✅ Modular code structure
✅ Responsive hospital-style UI
✅ FastAPI backend integration

---

# 🛠 Tech Stack

### Backend

* Python
* FastAPI
* TensorFlow / Keras
* LangChain
* ChromaDB
* Groq API

### Frontend

* HTML
* CSS
* JavaScript

### Deep Learning

* EfficientNet CNN Model

### Vector Database

* ChromaDB

### Embeddings

* sentence-transformers/all-MiniLM-L6-v2

### LLM

* Llama 3.1 8B Instant (Groq)

---

# 📂 Project Structure

```text
skin_disease_ai/
│── app.py
│── config.py
│── history.py
│── model_utils.py
│── rag_utils.py
│── query_mapper.py
│── prompt_template.py
│── class_names.json
│── skin_model_65acc.keras
│── chat_history.json
│
├── chroma__db/
│
├── templates/
│     └── index.html
│
├── static/
│     └── style.css
```

---

# ⚙️ Module Explanation

### app.py

Main FastAPI application.

Responsibilities:

* API routes
* Image upload handling
* Question handling
* Response generation

---

### model_utils.py

Handles CNN model prediction.

Responsibilities:

* Load EfficientNet model
* Image preprocessing
* Disease prediction
* Confidence score generation

---

### rag_utils.py

Handles Retrieval-Augmented Generation (RAG).

Responsibilities:

* Load ChromaDB
* Retrieve disease-specific context
* Generate AI answers using LLM

---

### query_mapper.py

Maps user questions into smart medical queries.

Example:

```text
treatment
↓
What is treatment of Psoriasis?
```

---

### prompt_template.py

Stores prompt template for AI.

Responsibilities:

* Restrict hallucinations
* Force short responses
* Ensure medical-context-only answers

---

### history.py

Stores consultation history.

Responsibilities:

* Session-based history
* Question-answer storage
* Date tracking

---

### config.py

Stores project configuration.

Responsibilities:

* API key
* Model paths
* ChromaDB path

---

# 🧠 How It Works

```text
Upload Skin Image
        ↓
CNN Model Prediction
        ↓
Disease Detected
        ↓
User Asks Question
        ↓
Query Mapping
        ↓
ChromaDB Retrieval
        ↓
Groq LLM Response
        ↓
Short Medical Answer
        ↓
Session History Saved
```

---

# 📸 Example Workflow

### Step 1: Upload image

User uploads skin image.

Example output:

```text
Detected Disease:
Psoriasis

Confidence:
87.2%
```

---

### Step 2: Ask Questions

Example:

```text
What is this?
Treatment?
Symptoms?
Who to consult?
Is it dangerous?
```

---

### Step 3: Get AI Answer

Example:

```text
Treatment for Psoriasis:

1. Topical creams
2. Phototherapy
3. Medicines for severe cases
```

---

# 💾 Consultation History

The system stores consultation sessions in:

```text
chat_history.json
```

Example:

```json
[
    {
        "session": 1,
        "date": "2026-06-05",
        "start_time": "08:50:40",
        "disease": "Psoriasis",
        "chats": [
            {
                "question": "treatment",
                "answer": "Use topical creams."
            }
        ]
    }
]
```

---

# 🔧 Installation

### Clone Project

```bash
git clone <your_repo_link>
cd skin_disease_ai
```

### Install Dependencies

```bash
pip install fastapi uvicorn
pip install tensorflow
pip install langchain
pip install langchain-groq
pip install langchain-chroma
pip install langchain-huggingface
pip install sentence-transformers
pip install python-multipart
pip install jinja2
```

---

# 🔑 Setup API Key

Open:

```text
config.py
```

Add your Groq API key:

```python
os.environ["GROQ_API_KEY"] = "YOUR_API_KEY"
```

---

# ▶️ Run Project

Run server:

```bash
uvicorn app:app --reload
```

Open browser:

```text
http://127.0.0.1:8000
```

---

# 🎯 Future Improvements

* Doctor recommendation system
* Multi-language support
* Voice assistant integration
* PDF medical report generation
* Top-3 disease predictions
* Authentication system
* Cloud deployment

---

# 👨‍💻 Author

**Junaid Hussain**
B.Tech CSE (AIML)

---

# 📌 Note

This project is for **educational and research purposes only** and should not replace professional medical consultation.
