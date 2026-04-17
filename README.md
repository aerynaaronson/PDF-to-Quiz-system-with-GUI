"# PDF Quiz Generator & Player

A Python toolset to convert PDF exam materials into a structured JSON format and then play those questions through a fullscreen GUI application.

## 🚀 Features
- **PDF to JSON**: Extracts questions, options, and answers from PDF files.
- **Terminal Quiz**: A lightweight CLI-based quiz player.
- **GUI Quiz**: A distraction-free, fullscreen Tkinter application for focused studying.

## 🛠️ Components

### 1. `jsonizer.py`
The extraction script. It processes the PDF and saves the result into `output.json`.
**Usage:**
```bash
python jsonizer.py
```

### 2. `quiz_app.py`
The terminal-based version of the quiz. Useful for quick tests without a GUI.
**Usage:**
```bash
python quiz_app.py
```

### 3. `quiz_gui.py`
The high-fidelity GUI version.
- **Fullscreen Mode**: Prevents desktop distractions.
- **Interactive Feedback**: Immediate color-coded feedback and detailed explanations.
- **Control**: Press `ESC` to exit the application.
**Usage:**
```bash
python quiz_gui.py
```

## 📋 Requirements
- Python 3.x
- `tkinter` (included with most Python installations)
- (Any other dependencies used by jsonizer.py, e.g., PyPDF2 or pdfplumber)

## 📖 How to Use
1. Run `jsonizer.py` to generate your `output.json` from your PDF.
2. Launch `quiz_gui.py` to start studying!
"