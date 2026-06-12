# 🚀 Getting Started with Nervestack

Welcome to the Nervestack Programming Language! This guide will help you quickly set up your environment and run your first .NSPL file.

---

## 📥 1. Download Nervestack

Download the latest release of Nervestack from GitHub:

👉 [Download Nervestack](https://github.com/ADIVIDAN1012/Nervestack-Labs/releases)

Extract the files and ensure you have access to the Nervestack interpreter or compiler (usually a .exe or .py runner depending on your platform).

---

## 🛠 2. Requirements

Nervestack is lightweight. You'll only need:

- A modern code editor (e.g., VS Code)
- Python (if the runner is Python-based)
- Command line access (Terminal / CMD / PowerShell)

No setup or installation needed beyond download and extract.

---

## 📂 3. File Structure

Your .NSPL files (Nervestack source code) should follow this structure:


your_project/
├── main.NSPL
├── utils/
│   └── helper.NSPL
└── data/
    └── sample.txt


Keep your logic modular and clean.

---

## ▶ 4. Running Your First Program

Nervestack uses a two-step execution process:

1. **Compile to JSON AST** (using Python frontend):
```bash
python -m src.frontend.parser main.NSPL
```

2. **Execute with C Runtime**:
```bash
NSPL.exe main.NSPL.json
```

This architecture provides near-native performance through the optimized C runtime.

---

## 📝 5. Hello, Nervestack!

```Nervestack
show "Hello, Nervestack World!"
```

Save it as `main.NSPL`, compile and run to see the output.

---

## 🌐 Explore More

- 🔑 [Keywords](Keywords)
- ⚙ [Builtins](Builtins)
- ❓ [FAQs](FAQs)

---

Start building user-centric programs with Nervestack today!

🧭 Happy Coding!  
— Nervestack Foundation