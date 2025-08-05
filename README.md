# 🚀 DevQueryX: Multi-Agent Coding Assistant

DevQueryX is a smart multi-agent system that classifies and routes developer queries to the appropriate AI agents — either for code generation, debugging, or conceptual explanations.

> Built for clarity, speed, and extensibility using Google's ADK and Gemini or any LLM.

---

## 📦 Features

- 🤖 **Multi-Agent Architecture**

  - `code_assistant_manager`: Core router agent
  - `code_agent`: Handles all code-related tasks (e.g. generate, fix, debug)
  - `info_agent`: Handles conceptual and theory-based queries

- 🧠 **Stateful Memory**

  - Tracks:
    - `user_questions`
    - `code_requests`
    - `info_requests`
    - `last_topic`
    - `important_insights`
    - `timestamps`: Each with `{timestamp, topic}` format

- 🧭 **Query Classification**

  - Types: `code`, `info`, `multi`, `ambiguous`
  - Routes based on keywords or dual-agent handling

- 🔁 **Task Delegation with Logs**

  - Every delegation is tracked using `log_delegation` tool

- ❓ **Ambiguity Handling**

  - Clarifies before routing when query is unclear (e.g., “What is Python?”)

- 💬 **Dynamic Interactions**

  - Combine code + explanation
  - Handle follow-up questions contextually

- 🌐 **Offline Friendly**

  - Switch Gemini with local LLM if needed (mock or real)

---

## 🧪 Sample Inputs & Behavior

| Input Query                                       | Behavior                              |
| ------------------------------------------------- | ------------------------------------- |
| `"Write a Python program to reverse a string"`    | ➡️ Routed to `code_agent`             |
| `"Explain the difference between list and tuple"` | ➡️ Routed to `info_agent`             |
| `"What is recursion and give example code"`       | ➗ Routed to both agents (multi)      |
| `"What is Python?"`                               | ❓ Asks for clarification (ambiguous) |
| `"Fix this Python error: IndexError"`             | 🧠 Routed to `code_agent` (debugging) |

---

## 🛠️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/DevQueryX.git
cd DevQueryX
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

> Ensure you’ve configured your `.env` file for Gemini or your preferred LLM

---

## 🚦 Run the Agent System
Because the project uses relative imports, you must run it from the root as a module:
```bash
# From root directory (where multi_agent/ folder is)
python -m multi_agent.main
```

You’ll be greeted with:

```bash
Welcome to Coding Assistant Chat!
Ask coding doubts or request code generation.
Type 'exit' or 'quit' to end the conversation.
```

---

### 🌐 API Key Setup and `.env` Configuration

This project uses the **Google Agent Development Kit (ADK)** and requires API credentials to run agents and access models (e.g., `gemini-1.5-flash`).

#### 🛠️ Step 1: Create Your API Key

- Go to the [Google AI Studio]() or your Google Cloud Console.
- Generate an **API key** for Gemini models.
- Enable access to the required model versions.

#### 🛡️ Step 2: Configure the `.env` File

Create a `.env` file in the root of the project:
```bash
GOOGLE_API_KEY=your_gemini_api_key

```

## 🧠 Architecture Overview

```bash
project/
├── agents/
│   ├── code_assistant_manager.py  # Manager agent with routing logic
│   ├── code_agent.py              # For coding queries
│   ├── info_agent.py              # For conceptual queries
├── tools/
│   └── tools.py                   # log_delegation and others
├── utils.py                       # classify_query and memory updater
├── main.py                        # CLI entry point
├── .env                           # API key for Gemini (optional)
└── requirements.txt               # Python dependencies
```

---

## 🔍 Example Memory State (after session)

```python
state = {
  "user_questions": ["What is Python?", "Reverse a string in Python"],
  "code_requests": ["Reverse a string in Python"],
  "info_requests": ["What is Python?"],
  "timestamps": [
    {"timestamp": "2025-08-06T01:00:00", "topic": "What is Python?"},
    {"timestamp": "2025-08-06T01:01:00", "topic": "Reverse a string in Python"}
  ],
  "last_topic": "Reverse a string in Python",
  "important_insights": ["Python slicing with [::-1] used to reverse strings"]
}
```

---

## 📌 To-Do & Roadmap

- [x] Multi-agent routing
- [x] Memory with timestamped topics
- [x] Ambiguous query handling
- [x] Delegation logging

---

## 📄 License

MIT License © 2025 Rayan Pinto
