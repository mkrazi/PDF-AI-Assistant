# PDF AI Assistant

An AI-powered PDF Question Answering application that allows users to upload PDF documents and ask questions about their content using Large Language Models (LLMs).

## Live Demo

[Try PDF AI Assistant](https://pdf-ai-assistant-01.streamlit.app/)

## Features

- Upload PDF documents.
- Extract and process PDF content.
- Split documents into smaller text chunks.
- Generate embeddings using Hugging Face.
- Store and search document vectors using FAISS.
- Ask questions about uploaded PDF documents.
- Generate AI-powered answers using OpenRouter.
- Simple and interactive Streamlit interface.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Frontend |
| LangChain | LLM application framework |
| Hugging Face | Text embeddings |
| FAISS | Vector database |
| OpenRouter | LLM API |
| PyPDF | PDF processing |

## How It Works

1. User uploads a PDF document.
2. The application extracts text from the PDF.
3. Text is divided into smaller chunks.
4. Hugging Face generates embeddings for the chunks.
5. FAISS stores the embeddings in a vector database.
6. When a user asks a question, FAISS retrieves relevant chunks.
7. The retrieved context is sent to the LLM through OpenRouter.
8. The AI generates an answer based on the PDF content.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mkrazi/PDF-AI-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd PDF-AI-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API key

Create a `.env` file in the project directory:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Get your API key from [OpenRouter](https://openrouter.ai/keys).

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Environment Variables

| Variable | Description |
|---|---|
| `OPENROUTER_API_KEY` | API key used to access OpenRouter models |

**Important:** Never upload your `.env` file or expose your API key publicly.

## Deployment

The application is deployed using Streamlit Community Cloud.

[Open Live Application](https://pdf-ai-assistant-01.streamlit.app/)

## Future Improvements

- Support multiple PDF uploads.
- Add chat history.
- Display source page numbers.
- Improve user interface.
- Add user authentication and usage limits.

## Author

**Razi**

GitHub: [@mkrazi](https://github.com/mkrazi)

---

If you find this project useful, consider giving the repository a star!