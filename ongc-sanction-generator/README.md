# ONGC Sanction Note Generator

AI-powered system to auto-draft ONGC-style sanction notes.

---

## Folder Structure

```
ongc-sanction-generator/
├── backend/
│   ├── server.py          ← Python web server (no Flask needed)
│   ├── ai_handler.py      ← Calls Anthropic Claude AI
│   └── export_handler.py  ← PDF and DOCX generation
├── frontend/
│   └── index.html         ← Complete UI (open in browser)
├── requirements.txt       ← Python packages
├── start.bat              ← Windows one-click launcher
├── start.sh               ← Mac/Linux one-click launcher
└── README.md              ← This file
```

---

## Step-by-Step Setup (Beginner Friendly)

### Step 1 — Install Python

1. Go to https://www.python.org/downloads/
2. Download **Python 3.10 or newer**
3. During install, **CHECK the box** that says "Add Python to PATH"
4. Click Install Now

To verify: Open Command Prompt and type:
```
python --version
```
You should see something like `Python 3.11.x`

---

### Step 2 — Get Your Anthropic API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Go to **API Keys** → Click **Create Key**
4. Copy the key (starts with `sk-ant-...`)
5. **Keep it safe — you'll need it in Step 4**

---

### Step 3 — Open the Project in VS Code

1. Download VS Code from https://code.visualstudio.com/
2. Open VS Code → File → Open Folder → Select `ongc-sanction-generator`

---

### Step 4 — Set Your API Key

#### On Windows (Command Prompt):
```
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

#### On Mac/Linux (Terminal):
```
export ANTHROPIC_API_KEY=sk-ant-your-key-here
```

> **Tip:** Or just double-click `start.bat` (Windows) / `start.sh` (Mac) — it will ask for the key.

---

### Step 5 — Install Dependencies

In VS Code Terminal (Ctrl+` to open), run:
```
pip install -r requirements.txt
```

This installs:
- `reportlab` — PDF generation
- `python-docx` — Word document generation

---

### Step 6 — Start the Server

#### Option A — Easy way (double-click):
- **Windows**: Double-click `start.bat`
- **Mac/Linux**: Right-click `start.sh` → Open Terminal → type `bash start.sh`

#### Option B — VS Code Terminal:
```
python backend/server.py
```

You'll see:
```
ONGC Sanction Note Generator
Server starting on http://localhost:8000
Open your browser: http://localhost:8000
```

---

### Step 7 — Use the App

1. Open your browser
2. Go to **http://localhost:8000**
3. Fill in the form fields
4. Click **Generate Sanction Note**
5. Edit the generated note as needed
6. Download as **PDF** or **DOCX**

---

## How to Stop the Server

Press **Ctrl + C** in the terminal window.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python` not found | Reinstall Python and check "Add to PATH" |
| `pip install` fails | Try `pip3 install -r requirements.txt` |
| Page not loading | Make sure server is running, try http://127.0.0.1:8000 |
| API Key error | Double-check key is set with `echo %ANTHROPIC_API_KEY%` |
| PDF/DOCX error | Run `pip install reportlab python-docx` manually |

---

## Technologies Used

| Layer | Technology |
|-------|-----------|
| Frontend | HTML, CSS, Vanilla JavaScript |
| Backend | Python (built-in `http.server` — no Flask!) |
| AI | Anthropic Claude API |
| PDF | ReportLab |
| Word | python-docx |

---

## Contact / Support

This system was built for ONGC Infocom Services, Cauvery Asset, Karaikal.
For issues, contact your system administrator.
