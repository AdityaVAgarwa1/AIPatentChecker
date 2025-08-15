# AI-Powered Patent Checker 🔍

An intelligent patent similarity analysis system that helps identify potential patent conflicts and product similarities using advanced AI and vector search technology.

## 🚀 Features

- **Smart Patent Analysis**: AI-powered similarity detection using multi-agent systems
- **Real Database Search**: No hallucinations - searches actual patent documents
- **Local Privacy**: Runs entirely on your machine using Ollama LLM
- **Interactive Web Interface**: Easy-to-use Streamlit application
- **Multi-Agent Intelligence**: Specialized AI agents for feature extraction and analysis

## 🛠️ Tech Stack

- **AI/ML**: CrewAI, LangChain, Ollama (Llama3), SentenceTransformers
- **Vector Database**: ChromaDB for semantic search
- **Frontend**: Streamlit web application
- **Document Processing**: PyPDF for patent PDF handling

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- Git (for cloning the repository)
- [Ollama](https://ollama.ai/) for local LLM support

## 🔧 Installation

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd "AI Patent Checker"
```

### Step 2: Create and Activate Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
# Install all required packages
pip install crewai "crewai_tools" "langchain-community" "ollama" "streamlit" "pypdf" "chromadb" "sentence-transformers" "duckduckgo-search"
```

### Step 4: Setup Ollama
```bash
# Install and start Ollama (if not already installed)
# Download from: https://ollama.ai/

# Pull the Llama3 model
ollama pull llama3:latest
```

## 📁 Project Structure
```
AI Patent Checker/
├── main/
│   ├── app.py              # Streamlit web application
│   ├── ingest_patents.py   # Patent PDF processing
│   ├── agent/
│   │   └── agents.py       # AI agents and search tools
│   └── crew/
│       └── crew.py         # Multi-agent orchestration
├── data/
│   ├── patents/            # Place your PDF patents here
│   └── patent_db/          # ChromaDB vector database
└── venv/                   # Virtual environment
```

## 🚀 Quick Start

### 1. Prepare Your Patent Database
```bash
# Create data directories
mkdir -p data/patents data/patent_db

# Place your patent PDF files in data/patents/
# Then run the ingestion script
python main/ingest_patents.py
```

### 2. Start the Application
```bash
# Make sure Ollama is running
ollama run llama3

# Start the Streamlit app
streamlit run main/app.py
```

### 3. Use the Application
1. Open your browser to `http://localhost:8501`
2. Enter a product description in the text area
3. Click "Run Analysis" to get patent similarity results
4. Review the detailed analysis report

## 💡 How It Works

1. **Document Ingestion**: PDF patents are processed and stored in ChromaDB vector database
2. **User Input**: Enter product description via web interface
3. **AI Processing**: Multi-agent crew analyzes features and searches database
4. **Semantic Search**: Vector similarity matching against patent database
5. **Report Generation**: Comprehensive analysis with real database results

## 🔍 Example Usage

**Input**: "A new smartphone with a dual-camera system, a curved OLED display, and a gesture-based user interface."

**Output**: Detailed analysis showing:
- Similar patents found in database
- Specific feature comparisons
- Recommendations and risk assessment

## 🛡️ Privacy & Security

- **Local Processing**: All analysis runs on your machine
- **No Data Sharing**: Patent data never leaves your infrastructure
- **Secure**: Uses local Ollama LLM instead of cloud APIs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙋‍♂️ Support

If you encounter any issues or have questions:
1. Check the [Issues](link-to-issues) page
2. Create a new issue with detailed description
3. Include error messages and system information

---
