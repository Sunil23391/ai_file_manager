
# 🧠 AI File Manager  
An interactive AI‑powered file management system using **Ollama function calling**, **Rich TUI**, and a clean modular Python architecture.

This application lets you chat naturally with an AI assistant that can **create folders, delete files, list directories, copy/move files, read/write content, zip folders, and more** — all through safe tool execution.

---

## 🚀 Features

- ✅ AI agent powered by **Ollama function calling**
- ✅ 10+ built‑in file tools
- ✅ Modular, production‑ready folder structure
- ✅ Beautiful Rich-based terminal UI
- ✅ Logging support
- ✅ Easily extensible tool registry
- ✅ Clean separation of UI, logic, and configuration

---

## 📁 Project Structure

```
ai_file_manager/
│
├── app/
│   ├── ai_engine.py      # AI engine + tool routing
│   ├── console_ui.py     # Terminal UI
│   ├── main.py           # Application entry point
│   └── __init__.py
│
├── tools/
│   ├── create_folder.py
│   ├── delete_folder.py
│   ├── list_files.py
│   ├── copy_file.py
│   ├── move_file.py
│   ├── read_file.py
│   ├── write_file.py
│   ├── delete_file.py
│   ├── get_info.py
│   ├── zip_folder.py
│   └── __init__.py
│
├── config/
│   ├── settings.py
│   └── __init__.py
│
├── logs/
│   └── app.log
│
├── README.md
└── requirements.txt
```

---

## 🔧 Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd ai_file_manager
```

### 2. Create and activate a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/macOS**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install and prepare Ollama  
Download Ollama:  
https://ollama.com/download

Pull the required model:
```bash
ollama pull functiongemma
```

---

## ▶️ Running the Application

Start the AI File Manager:

```bash
python -m app.main
```

You should see:

```
┌──────────────────────────────┐
│        AI File Manager        │
│  I can manage your files!     │
└──────────────────────────────┘
```

---

## 🧰 Available Tools

The AI can automatically call these tools:

| Tool Name       | Description |
|----------------|-------------|
| create_folder  | Create a new directory |
| delete_folder  | Delete directory (recursive) |
| list_files     | List items in a directory |
| copy_file      | Copy a file from src to dest |
| move_file      | Move a file from src to dest |
| read_file      | Read file text |
| write_file     | Write text to a file |
| delete_file    | Delete a file |
| file_info      | Get file metadata (size, timestamps) |
| zip_folder     | Zip an entire folder |

---

## 💡 Example Usage

### User:
```
Create a folder called demo_project
```

### AI:
```
Creating folder…
Folder 'demo_project' created successfully.
```

---

## 🧩 Adding New Tools

1. Create a new file in the `/tools` folder  
2. Add your Python function  
3. Export it in `tools/__init__.py`  
4. Register it in the `TOOLS` dictionary (ai_engine.py)

The AI can now call it automatically.

---

## 📝 Configuration

Modify global settings in:

```
config/settings.py
```

Example:

```python
MODEL_NAME = "functiongemma"
SYSTEM_PROMPT = "You are an AI file manager assistant."
```

---

## 🐞 Logs

Runtime logs are stored in:

```
logs/app.log
```

---

## 🤝 Contributing

Pull requests are welcome!  
Feel free to extend tooling, improve AI behavior, or enhance the terminal UI.

---

## 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Acknowledgments

Built using:

- Ollama (local AI execution)
- Rich (beautiful terminal UI)
- Python
