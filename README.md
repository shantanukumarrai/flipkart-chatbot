# 🛒 Flipkart Product Recommender Chatbot

A production-ready AI-powered product recommendation chatbot built with **RAG (Retrieval-Augmented Generation)**, **LangChain**, **ChromaDB**, and **Groq LLM** — deployed with a beautiful Flipkart-style UI.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![LangChain](https://img.shields.io/badge/LangChain-0.3-orange)
![ChromaDB](https://img.shields.io/badge/ChromaDB-1.5-purple)
![Groq](https://img.shields.io/badge/Groq-LLaMA3-red)

---

## 🚀 Features

- 🤖 **RAG Pipeline** — Retrieves relevant products from vector store and generates intelligent responses
- 💬 **Conversational AI** — Powered by Groq's LLaMA 3.1 model for fast, accurate responses
- 🗄️ **ChromaDB** — Local vector database for storing product embeddings
- 🎨 **Beautiful UI** — Flipkart-inspired chat interface with categories and quick suggestions
- ⚡ **Fast API** — Flask REST API backend with CORS support
- 📊 **Monitoring Ready** — Prometheus metrics integrated

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | HTML, CSS, JavaScript |
| **Backend** | Python, Flask |
| **AI/RAG** | LangChain, LangGraph |
| **LLM** | Groq (LLaMA 3.1 8B) |
| **Vector DB** | ChromaDB |
| **Embeddings** | HuggingFace (all-MiniLM-L6-v2) |
| **Monitoring** | Prometheus, Grafana |
| **Container** | Docker, Kubernetes |

---

## 📁 Project Structure
---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.11+
- Groq API Key (free at [console.groq.com](https://console.groq.com))

### 1. Clone the repository
```bash
git clone https://github.com/shantanukumarrai/flipkart-chatbot.git
cd flipkart-chatbot
```

### 2. Install dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 3. Setup environment variables
Create a `.env` file in the `backend/` folder:
```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant
COLLECTION_NAME=flipkart_products
CHROMA_DB_PATH=./chroma_db
```

### 4. Download Dataset
Download [Flipkart Products Dataset](https://www.kaggle.com/datasets/PromptCloudHQ/flipkart-products) from Kaggle and place `flipkart_com-ecommerce_sample.csv` in the `backend/` folder.

### 5. Ingest data into ChromaDB
```bash
cd backend
python ingest.py
```

### 6. Start the Flask server
```bash
python app.py
```

### 7. Start the Frontend
```bash
cd ../frontend
python -m http.server 8080
```

Open [http://localhost:8080](http://localhost:8080) in your browser! 🎉

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| POST | `/chat` | Send message to chatbot |
| GET | `/metrics` | Prometheus metrics |

### Example Request
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "suggest me a mobile under 10000"}'
```

### Example Response
```json
{
  "response": "Here are some great mobile phones under ₹10,000...",
  "status": "success"
}
```

---

## 🏗️ Architecture
---

## 🐳 Docker (Coming Soon)
```bash
docker-compose up --build
```

---

## ☸️ Kubernetes (Coming Soon)
```bash
kubectl apply -f k8s/
```

---

## 👨‍💻 Author

**Shantanu Kumar Rai**
- GitHub: [@shantanukumarrai](https://github.com/shantanukumarrai)

---

## ⭐ Show your support

Give a ⭐ if this project helped you!