# 🚀 Getting Started with Beacon

Welcome to the Beacon Programming Language! This guide will help you quickly set up your environment and run your first .bpl file.

---

## 📥 1. Download Beacon

Download the latest release of Beacon from GitHub:

👉 [Download Beacon](https://github.com/ADIVIDAN1012/Beacon-Labs/releases)

Extract the files and ensure you have access to the Beacon interpreter or compiler (usually a .exe or .py runner depending on your platform).

---

## 🛠 2. Requirements

Beacon is lightweight. You'll only need:

- A modern code editor (e.g., VS Code)
- Python (if the runner is Python-based)
- Command line access (Terminal / CMD / PowerShell)

No setup or installation needed beyond download and extract.

---

## 📂 3. File Structure

Your .bpl files (Beacon source code) should follow this structure:


your_project/
├── main.bpl
├── utils/
│   └── helper.bpl
└── data/
    └── sample.txt


Keep your logic modular and clean.

---

## ▶ 4. Running Your First Program

Beacon uses a two-step execution process:

1. **Compile to JSON AST** (using Python frontend):
```bash
python -m src.frontend.parser main.bpl
```

2. **Execute with C Runtime**:
```bash
BPL.exe main.bpl.json
```

This architecture provides near-native performance through the optimized C runtime.

---

## 📝 5. Hello, Beacon!

```beacon
show "Hello, Beacon World!"
```

Save it as `main.bpl`, compile and run to see the output.

---

## 🌐 Explore More

- 🔑 [Keywords](Keywords)
- ⚙ [Builtins](Builtins)
- ❓ [FAQs](FAQs)

---

Start building user-centric programs with Beacon today!

🧭 Happy Coding!  
— Beacon Foundation