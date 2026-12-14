# 🎓 StudyMate AI – Your Personal AI Study Assistant

## 1. Project Overview

StudyMate AI is an AI-powered study assistant designed to help students understand, revise, and practise their learning materials.

Users can upload PDF or TXT documents and use artificial intelligence to ask questions, generate summaries, create quizzes, and prepare flashcards based on their study materials.

## 2. Project Goals

The main goal is to provide students with a simple and interactive application that makes studying and revision more efficient.

The application aims to:
- Make learning materials easier to understand.
- Generate summaries of lengthy notes.
- Support active learning through quizzes.
- Improve memorisation using flashcards.
- Provide AI-powered answers based on uploaded documents.

## 3. Main Features

- **Document Upload:** Upload PDF and TXT study materials.
- **Ask AI:** Ask questions about uploaded documents.
- **Summarise Notes:** Generate summaries of study materials.
- **Generate Quiz:** Create questions for self-assessment.
- **Generate Flashcards:** Generate revision flashcards.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| Google Gemini API | AI-powered features |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |

## 5. Project Structure

```text
StudyMateAI/
│
├── app/
│   ├── main.py
│   ├── document_processor.py
│   └── ai_services.py
│
├── uploads/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 6. Installation and Setup

### Prerequisites
- Python 3.13 or a compatible version.
- pip package manager.
- A Google Gemini API key.

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd StudyMateAI
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_configured_gemini_model
```

Replace the placeholder values with your own Gemini API credentials and configured model.

**Important:** Never upload your `.env` file or expose your API key publicly.

### Step 6: Run the application

```bash
python -m streamlit run app/main.py
```

The application will be available at:

`http://localhost:8501`

## 7. Testing

The main application features have been functionally tested, including document processing and the AI-powered study tools.

## 8. Future Improvements

Potential improvements include:

- Multiple document uploads.
- OCR support for scanned PDFs.
- Page references in AI-generated answers.
- Quiz difficulty selection.
- Interactive flashcards with progress tracking.
- Saving study history.
- Further accuracy and usability evaluation.

---

Developed as a Python-based AI study assistant project.
