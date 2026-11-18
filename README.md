# DataTidy 🧹

## Overview
DataTidy is an automated data cleaning tool built with Python. It helps businesses, freelancers, and e-commerce owners clean their messy CSV files quickly and efficiently.

## ✨ Features
- **Batch Processing:** Automatically detects and processes all `.csv` files in a folder.
- **Remove Duplicates:** Identifies and removes duplicate rows automatically.
- **Handle Missing Values:** Fills missing data with a default "Unknown" value to prevent data loss.
- **Error Handling:** Safely skips corrupted or empty files without crashing the entire process.
- **Automated Reporting:** Generates a text report for each file, detailing what was cleaned.
- **Excel Export:** Saves the final cleaned data as a professional `.xlsx` Excel file.

## 🚀 How to Use
1. Place your messy `.csv` files in the same folder as `main.py`.
2. Open your terminal and run:
   ```bash
   python main.py
The tool will generate:

cleaned_[filename].xlsx (Your clean Excel file)

report_[filename].txt (A summary of the cleaning process)

🛠️ Requirements
Python 3.x

pandas

openpyxl

Install dependencies using:
pip install pandas openpyxl

👨‍💻 Author
Built as a real-world project to solve data management pain points for small businesses.