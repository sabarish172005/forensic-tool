# 🔍 File System Forensic Analyser

## 📸 Screenshots

### Main Interface
![Main Interface](screenshots/main-interface.png)

### File Carving
![File Carving](screenshots/file-carving.png)

### Forensic Analysis
![Analysis](screenshots/analysis.png)
A comprehensive digital forensic tool for file system analysis and evidence recovery. This tool provides advanced capabilities for disk image analysis, deleted file recovery, timeline reconstruction, and metadata extraction.

![Forensic Tool](https://img.shields.io/badge/Forensics-Tool-blue)
![Python](https://img.shields.io/badge/Python-3.11+-green)
![Flask](https://img.shields.io/badge/Flask-3.0-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🎯 Features

### 🔐 Evidence Integrity
- **MD5 & SHA-256 Hashing**: Automatic hash generation for chain of custody
- **Forensically Sound**: Maintains evidence integrity throughout analysis
- **Legal Admissibility**: Court-ready reports and documentation

### 💾 Evidence Recovery
- **File Carving**: Signature-based recovery from unallocated space
- **Deleted File Recovery**: Retrieve intentionally deleted files
- **Multi-Format Support**: JPG, PNG, PDF, ZIP, and more

### 📊 Timeline Analysis
- **Chronological Reconstruction**: File system event timeline
- **MAC Times**: Modified, Accessed, Created timestamps
- **Activity Mapping**: User activity correlation

### 🔬 Metadata Extraction
- **EXIF Data**: Extract metadata from images
- **File Attributes**: Comprehensive file system metadata
- **Hidden Data**: Reveal concealed information

### 📄 Reporting
- **JSON Reports**: Structured forensic analysis output
- **Evidence Documentation**: Complete chain of custody records
- **Export Capabilities**: Data export for further analysis

---

## 🛠️ Technology Stack

- **Backend**: Python 3.11+, Flask
- **File Processing**: Pillow (PIL), pandas, numpy
- **Data Analysis**: scikit-learn, matplotlib
- **Cryptography**: pycryptodome
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)

---

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git

### Quick Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/forensic-tool.git
cd forensic-tool

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
cd backend
python app.py
