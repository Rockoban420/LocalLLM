# my-llm-project

A lightweight Python project that talks to a local Ollama model using a simple wrapper and a tiny command-line app.

This README is written for non-technical users and contains copy-paste commands for both macOS and Windows.

---

## Quick overview

What this project does:
- Uses Ollama (a local model runner) to host a model on your machine.
- Provides a tiny Python app (src/app.py) that sends prompts to the local model and prints responses.

What you'll need (minimum):
- A computer running macOS or Windows
- Internet access to download software
- Administrator rights to install software (may be required)

If you do not have Python or Ollama installed, follow the platform-specific steps below.

---

## macOS - step-by-step (copy & paste)

1) Open Terminal (press Cmd+Space, type "Terminal", press Enter).

2) Install Python (if not already installed)
- Easiest: download the macOS installer from https://python.org and run it.
- If you use Homebrew, you can run:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"   # only if you don't have Homebrew
brew update
brew install python
```

Verify Python is available:

```bash
python3 --version
pip3 --version
```

3) Install Ollama
- Visit https://ollama.com and follow the macOS install instructions (download and run the installer or follow Homebrew instructions if provided).
- After installation, start the Ollama service in a terminal window (this keeps it running while you use the app):

```bash
ollama serve
```

Leave that terminal open. In a new Terminal window continue below.

4) Prepare the project and Python environment

```bash
cd path/to/my-llm-project   # replace with the folder path where you saved this project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

5) Pull and create the model (copy & paste)

```bash
ollama pull llama3.2:3b
ollama create my-llm-project -f Modelfile
```

6) Run the app

Single prompt:

```bash
python src/app.py "Write a short summary of the benefits of running a local LLM on your computer"
```

Interactive chat:

```bash
python src/app.py
```

---

## Windows - step-by-step (copy & paste)

1) Open PowerShell:
- Press Start, type "PowerShell", right-click "Windows PowerShell" and choose "Run as administrator" for installs.

2) Install Python (if not installed)
- Easiest: install from the Microsoft Store (search "Python 3.11" in the Store) OR download the Windows installer from https://python.org and run it.
- During installation from python.org, check "Add Python to PATH".

Verify Python:

```powershell
python --version
pip --version
```

3) Install Ollama
- Visit https://ollama.com and follow the Windows installation instructions (download an installer or follow guidance on the website).
- After installation, start the Ollama service in PowerShell (leave it running):

```powershell
ollama serve
```

Leave that PowerShell window open. Open a new PowerShell window to continue.

4) Prepare the project and Python environment

```powershell
cd C:\path\to\my-llm-project   # update path accordingly
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

5) Pull and create the model (copy & paste)

```powershell
ollama pull llama3.2:3b
ollama create my-llm-project -f Modelfile
```

6) Run the app

Single prompt:

```powershell
python src/app.py "Write a short summary of the benefits of running a local LLM on your computer"
```

Interactive chat:

```powershell
python src/app.py
```

---

## Quick API check (useful if something fails)

After `ollama serve` is running, test the API with curl (macOS or Windows with curl available):

```bash
curl http://localhost:11434/api/generate -d '{"model":"my-llm-project","prompt":"Hello"}'
```

If you get a JSON response with a `response` field, the server and model are working.

---

## Troubleshooting: "Only one usage of each socket address" (port 11434 in use)

This error means another program is already using the port Ollama wants to use.

Windows (copy & paste):

1) Find the process using the port:

```powershell
netstat -ano | findstr :11434
```

2) Look at the last column to get the PID (e.g., 12345). Find the process name:

```powershell
tasklist /FI "PID eq 12345"
```

3) If the process is an old Ollama instance or something you recognize and it is safe to stop, kill it:

```powershell
taskkill /PID 12345 /F
```

4) If unsure, rebooting the machine will also free the port.

macOS (copy & paste):

1) Find the process using the port:

```bash
lsof -i :11434
```

2) Kill the process by PID (only if safe):

```bash
kill -9 12345
```

---

## Common errors & fixes

- "ollama: command not found" or similar: Ollama is not installed or not on PATH. Re-run the installer from https://ollama.com and make sure the terminal you use can run `ollama`.
- Python errors like "ModuleNotFoundError: requests": Did you activate the virtual environment before running `pip install -r requirements.txt`? Make sure you used the activate command above.
- If `ollama create` fails: ensure you pulled the base model (ollama pull ...) and that Modelfile is present in the project folder. Run `ollama list` or `ollama models` to confirm.

---

## If you don't want to install Python (alternative)

If installing Python is a blocker, the simplest non-technical option is to ask someone to run the setup steps for you, or to use a machine that already has Python installed. Packaging a standalone executable (so Python does not need to be installed) is possible but requires an additional step (creating an EXE with PyInstaller on Windows or a macOS app bundle), which is out of scope for this project right now.

---

## Notes for power users (optional)

- You can change the model or base URL with environment variables:

```bash
export OLLAMA_MODEL=my-llm-project
export OLLAMA_BASE_URL=http://localhost:11434
```

- To use the official Ollama Python SDK instead of this simple client, see: https://github.com/ollama/ollama-python

---

If anything above is unclear, copy the error text and ask for help (paste the exact terminal output). Even if you're not technical, I can help interpret the messages and give precise copy-paste commands to resolve the issue.
