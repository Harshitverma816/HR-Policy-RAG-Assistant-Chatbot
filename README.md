# HR Policy RAG Assistant Chatbot

## 1. Project overview and objectives

Employees often need quick answers about leave, probation, notice periods or expense claims, and finding them in a policy handbook takes time. This chatbot answers those questions in plain language using Retrieval-Augmented Generation (RAG): it retrieves the relevant passages from the handbook and answers from them.

**Objectives**

- Answer HR policy questions from the company’s own document.
- Reduce made-up answers by instructing the model to say when it doesn’t know.
- Keep each stage of the RAG pipeline in its own small, readable module.
- Offer both a web chat and a command-line demo.

## 2. Features and key functionalities

- Streamlit chat interface, plus a command-line demo
- Agent that searches the policy through a `search_hr_policy` tool
- FAISS vector index saved to disk and reused on later runs
- Settings (models, chunking, top-k, system prompt) kept in one file
- Step-by-step notebook (`rag.ipynb`) showing how the pipeline was built

## 3. Technologies and libraries used

| Part | Tool |
|---|---|
| Language | Python |
| Framework | LangChain |
| LLM | `openai/gpt-oss-20b` on Groq (temperature 0) |
| Embeddings | `jina-embeddings-v2-base-en` |
| Vector store | FAISS |
| Interface | Streamlit |

Chunk size is 500 characters with an overlap of 50.

**Libraries:** `langchain`, `langchain-core`, `langchain-community`, `langchain-groq`, `langchain-text-splitters`, `faiss-cpu`, `streamlit`, `python-dotenv`, and `jupyter` with `ipykernel` for the notebook.

## 4. Project architecture and workflow

```mermaid
flowchart LR
    A[HR_Policy.txt] --> B[Split into chunks] --> C[Jina embeddings] --> D[(FAISS index)]
    Q[Question] --> E[LangChain agent<br>Groq LLM]
    E -->|search_hr_policy| D
    D -->|top 3 chunks| E
    E --> F[Answer]
```

## 5. Installation and setup instructions

You need Python 3.10 or later, a [Groq API key](https://console.groq.com/keys) and a [Jina API key](https://jina.ai/embeddings/).

```bash
git clone https://github.com/Harshitverma816/HR-Policy-RAG-Assistant-Chatbot.git
cd HR-Policy-RAG-Assistant-Chatbot

python -m venv env
source env/bin/activate        # Windows: env\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key
```

## 6. Folder structure

```
├── app.py                  # Streamlit chat app
├── main.py                 # Command-line demo
├── rag.ipynb               # Prototype notebook
├── requirements.txt
├── data/
│   ├── HR_Policy.txt       # Source document
│   └── faiss_index/        # Saved vector index
└── hr_assistant/
    ├── config.py           # Settings and API key checks
    ├── document_loader.py  # Load the document
    ├── splitter.py         # Chunk it
    ├── embeddings.py       # Embedding model
    ├── vector_store.py     # Build, save, load, retrieve
    ├── tools.py            # Search tool
    ├── llm.py              # Groq chat model
    ├── agent.py            # Agent setup
    └── pipeline.py         # Connects everything
```

## 7. Step-by-step implementation

1. **Load the document** (`document_loader.py`): `TextLoader` reads `data/HR_Policy.txt` as UTF-8.
2. **Split it** (`splitter.py`): `RecursiveCharacterTextSplitter` makes 500-character chunks with a 50-character overlap.
3. **Create embeddings** (`embeddings.py`): Jina turns text into vectors.
4. **Store and retrieve** (`vector_store.py`): FAISS indexes the vectors, saves them to disk and returns the top 3 matches.
5. **Build the search tool** (`tools.py`): the retriever is wrapped as `search_hr_policy`.
6. **Connect the LLM** (`llm.py`): `ChatGroq` loads the model at temperature 0.
7. **Create the agent** (`agent.py`): the LLM, tool and system prompt are combined with `create_agent`.
8. **Wire the pipeline** (`pipeline.py`): `build_hr_assistant()` builds the agent and `ask()` returns its answer.
9. **Add the interfaces** (`app.py`, `main.py`): a Streamlit chat and a command-line demo.

## 8. How to run the project

From the project root:

```bash
streamlit run app.py   # web chat
python main.py         # command-line demo
```

**Example questions**

- How many days of earned leave do I get?
- What is the notice period during probation?
- Can I work from home every day?
- What is the deadline for submitting expense claims?

**Using your own policy document**

1. Replace `data/HR_Policy.txt` with your document (UTF-8 text).
2. Delete the `data/faiss_index/` folder. The app reuses a saved index and does not detect document changes.
3. Update the topic list in the tool description in `hr_assistant/tools.py` if your topics differ.
4. Run the app again to rebuild the index.

## 9. About me

**Harshit Verma**

Aspiring Data Analyst focused on turning raw transactional data into decisions — comfortable across the full stack from SQL data modeling to Python analysis to BI storytelling. Open to data analyst roles in reporting, dashboarding, and analysis.

I use Python, SQL, and Power BI to clean data, investigate business questions, and communicate findings through dashboards and analysis. This project demonstrates an end-to-end workflow: preparing messy data, building a linked deal/investor data model, analysing trends with Python and SQL, and presenting business recommendations in Power BI.

- Email: Harsh692002@gmail.com
- LinkedIn: [Harshit Verma](https://www.linkedin.com/in/harshit-verma-468b94398)
- GitHub: [Harshitverma816](https://github.com/Harshitverma816)
- Project repository: [Startup Funding Analysis](https://github.com/Harshitverma816/Startup_funding_analysis)
