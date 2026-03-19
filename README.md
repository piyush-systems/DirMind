# 🧠 DirMind

**DirMind** is a smart command-line tool that analyzes your folders, evaluates their organization, and suggests improvements.

Instead of just listing files, DirMind **understands your directory structure**, detects clutter, and gives actionable insights to organize your workspace efficiently.

---

## 🚀 Features

* 📂 Scans any directory using CLI
* 📊 File distribution by type (extensions + categories)
* 🧠 Folder health score (0–100)
* ⚠️ Detects clutter and mixed file types
* 💡 Smart suggestions to organize files
* 🚫 Avoids unnecessary suggestions for already organized folders

---

## 🧪 Example Output

```
📁 DIRECTORY REPORT
==============================
🔍 Scanning: C:/Users/YourName/Downloads
✅ Scan complete

📊 FILE DISTRIBUTION
------------------------------
.jpg: 12
.png: 5
.mp4: 3
.pdf: 8
.py: 4
(no extension): 2

📊 CATEGORY DISTRIBUTION
------------------------------
Images: 17
Videos: 3
Documents: 8
Code: 4
Others: 2

📦 SUMMARY
------------------------------
Total files: 34
Total folders: 5
Total size: 512.45 KB

🧠 FOLDER HEALTH
------------------------------
Score: 61/100
Reasons:
- Too many mixed file types
- Too many files in one folder

💡 SUGGESTIONS
------------------------------
- Create 'Images' folder and move 17 files
- Create 'Documents' folder and move 8 files
- Create 'Code' folder and move 4 files
- Review uncategorized files manually
```

---

## ⚙️ Usage

Run the tool from terminal:

```
python inspector.py "path_to_directory"
```

If no argument is provided, the tool will prompt for input.

---

## 🛠 Tech Stack

* Python 3
* Built-in `os` and `sys` modules

---

## 📌 Future Improvements

* Automatic file organization (move files)
* GUI version
* Scheduled cleanup
* Configurable categories

---

## 👤 Author

Built by someone who prefers systems that **think before acting**.
