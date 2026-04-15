# 🤖 Selenium Form Automation Project

Automates form filling using Selenium by reading user data from a text file and submitting it to a demo website.

---

## 📌 Features

* 📂 Read multiple users data from `.txt` file
* 🌐 Automatically open browser and fill forms
* ⚡ Supports multiple submissions in loop
* 🧠 Smart wait handling using Selenium waits
* 📋 Logs success & failure results
* 🛠️ Configurable settings (URL, headless mode, wait time)

---

## 🛠️ Tech Stack

* Python 🐍
* Selenium 🌐
* WebDriver Manager ⚙️

---

## 📂 Project Structure

```
selenium_project/
│
├── data/
│   └── formdata.txt          # Form data input
│
├── config/
│   └── settings.py           # Configuration (URL, paths, settings)
│
├── utils/
│   └── file_reader.py        # Reads data from TXT file
│
├── driver/
│   └── browser.py            # Browser setup
│
├── forms/
│   └── form_filler.py        # Form automation logic
│
├── logs/
│   └── results.txt           # Output logs (auto-generated)
│
├── main.py                   # Main execution script
└── requirements.txt
```

---

## ⚙️ Configuration

Edit `config/settings.py`:

```python
FORM_URL = "https://demoqa.com/automation-practice-form"

DATA_FILE = "data/formdata.txt"
LOG_FILE  = "logs/results.txt"

HEADLESS = False   # True = background run
WAIT_TIME = 10     # Seconds
```

---

## 📥 Installation

```bash
git clone <your_repo_url>
cd selenium_project
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python main.py
```

✔ Browser will open
✔ Forms will be filled automatically
✔ Results will be saved in `logs/results.txt`

---

## 📄 Input Format (formdata.txt)

```txt
first_name,last_name,email,gender,mobile,hobby,city
John,Doe,john@example.com,Male,9876543210,Sports,New York
Jane,Smith,jane@example.com,Female,9123456780,Reading,London
```

---

## 📋 Output Example

```
Form 1 - John Doe - ✅ SUCCESS
Form 2 - Jane Smith - ❌ FAILED: Element not found
```

---

## 🚀 Future Improvements

* 📸 Screenshot on failure
* 📊 CSV/Excel support
* 🌍 Multiple browser support (Firefox, Edge)
* 🧪 PyTest integration for testing

---

## 🤝 Contributing

Feel free to fork this repo and improve it. Pull requests are welcome!

---

## 👨‍💻 Author

MD JAMAL MASNOON