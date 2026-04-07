# LangChain Structured Output Parser
[![LangChain](https://img.shields.io/badge/Framework-LangChain-green)](https://www.langchain.com/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![JSON](https://img.shields.io/badge/Format-JSON-orange)](https://www.json.org/)

## 🏗️ Project Overview
This repository demonstrates the use of the **`StructuredOutputParser`** in LangChain. This parser is ideal for developers who need structured JSON responses from an LLM but prefer a more lightweight approach than Pydantic. By defining a list of `ResponseSchema` objects, we can instruct the model to return multiple specific data points (e.g., answer, source, and confidence score) in a single, machine-readable format.

---

## 🛠️ Key Technical Implementations

### 1. Schema-Based Prompting
* **`ResponseSchema` Definition:** Defining the "name" and "description" for each piece of data we want the AI to extract.
* **Dynamic Formatting:** Using `parser.get_format_instructions()` to automatically tell the LLM exactly how to structure its JSON response.

### 2. Multi-Field Extraction
* **Complex Payloads:** Extracting diverse data types in one go—transforming a single paragraph of text into a structured dictionary with keys for "Summary," "Keywords," and "Sentiment."

### 3. Parser-Model Synergy
* **LCEL Pipeline:** Building a clean flow: `PromptTemplate | ChatModel | StructuredOutputParser`.
* **Reliability:** Ensuring that even if the LLM adds conversational filler, the parser can isolate and extract the valid JSON block.

---

## 💻 Tech Stack
* **Language:** Python 3.9+
* **Orchestration:** LangChain (`langchain-core`, `langchain-google-genai`)
* **Model:** Google Gemini Pro
* **Environment:** `python-dotenv`

---

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/langchain-structured-output-orchestrator.git](https://github.com/your-username/langchain-structured-output-orchestrator.git)

2. **Install Dependencies:**
   ```bash
   pip install -U langchain-core langchain-google-genai python-dotenv

3. **Setup API Key:**
   Create a .env file in the root directory:
   ```bash
   GOOGLE_API_KEY=your_gemini_key_here

4. **Run the Implementation:**
   ```bash
   python structured_output_parser.py   
