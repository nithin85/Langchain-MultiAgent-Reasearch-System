## 🛠️ Technologies Used

| Technology | Purpose |
| :--- | :--- |
| **LangChain** | Multi-agent orchestration and chain management |
| **OpenAI GPT-4o-mini** | Language model for agents and chains |
| **Streamlit** | Interactive web UI |
| **Tavily API** | Web search and information retrieval |
| **BeautifulSoup4** | HTML parsing and content extraction |
| **Trafilatura** | Web content extraction |
| **Readability-lxml** | Article content extraction |
| **Python-dotenv** | Environment configuration management |
| **Rich** | Terminal output formatting |

## 📋 Prerequisites

* Python 3.11 or higher
* OpenAI API Key
* Tavily API Key

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/LangChain-Multi-Agent-Research-System.git
cd LangChain-Multi-Agent-Research-System
```

### 2. Create Environment

**Using Conda:**

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
```

**Or using `venv`:**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

Get your keys from:
* [OpenAI API](https://openai.com)
* [Tavily API](https://tavily.com)

## 💡 Usage

### Run with Streamlit UI (Recommended)

```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

### Run as a Script

```bash
python main.py
```

Edit the `topic` variable in `main.py` to research different topics.

## 📁 Project Structure

```text
.
├── app.py                      # Streamlit web interface
├── main.py                     # CLI entry point
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── LICENSE                     # License file
├── demo.excalidraw             # Architecture diagram
│
└── src/
    ├── __init__.py
    ├── agents/
    │   ├── __init__.py
    │   └── agents.py           # Search, Reader, Writer, Critic agents
    ├── tools/
    │   ├── __init__.py
    │   └── tools.py            # web_search, scrape_url tools
    └── pipelines/
        ├── __init__.py
        └── pipeline.py         # Main research orchestration
```
