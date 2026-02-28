# 🎓 CampusHub AI: Autonomous Academic Agent

**CampusHub AI** is an intelligent assistant built to streamline the university experience for students. Unlike a traditional chatbot, this agent is grounded in real academic data using **RAG (Retrieval-Augmented Generation)** and can perform real-world actions like sending automated email reminders via **n8n**.



---

## 🚀 Key Features
- **Fact-Based Intelligence:** Uses RAG to answer questions about the VIT syllabus and schedules with zero hallucinations.
- **Action-Oriented:** Integrated with **n8n webhooks** to trigger automated, personalized email alerts.
- **High Performance:** Powered by **Groq's Llama 3.1** for sub-second inference speeds.
- **Secure Access:** Simulated domain-restricted login system (only `@vit.edu` emails allowed).

---

## 🛠️ Technical Stack
- **Frontend:** Streamlit (Python)
- **Backend:** FastAPI (Asynchronous Python)
- **LLM Engine:** Groq (Llama-3.1-8b-instant)
- **RAG Pipeline:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **Automation:** n8n (Workflow Orchestration)
- **Validation:** Pydantic



---

## 🏗️ How It Works
1. **Data Ingestion:** Academic documents are split into **Fixed-Size Character Chunks** with overlap to preserve semantic context.
2. **Vector Search:** User queries are converted into **Embeddings** and compared against the document vector store using **Cosine Similarity**.
3. **Prompt Augmentation:** The retrieved context is injected into the system prompt to ground the LLM's response.
4. **Action Trigger:** When a student requests a reminder, the backend fires a **JSON Payload** to an n8n webhook for Gmail delivery.

---

## ⚙️ Setup & Installation
1. **Clone the repository:**
   `git clone https://github.com/YOUR_USERNAME/SmartCampus-AI-Agent.git`

2. **Activate Virtual Environment:**
   `.\venv\Scripts\activate`

3. **Install Dependencies:**
   `pip install -r requirements.txt`

4. **Run the Project:**
   - **Backend:** `uvicorn main:app --reload --port 8000`
   - **Frontend:** `streamlit run app.py`

---

## 👨‍💻 Developed By
**Ayush Borade** *First-Year B.Tech Computer Science (AI Specialization)* *VIT Pune*