# 🔐 Password Strength Analyzer

A real-time password security analysis tool that evaluates password strength using rule-based heuristics and provides actionable improvement suggestions to enhance password security.

---

##  Features

-  Real-time password strength evaluation  
-  Rule-based security analysis using pattern detection  
-  Detects weak patterns (missing uppercase, lowercase, digits, special characters, etc.)  
-  Dynamic strength scoring system (Weak → Moderate → Strong → Very Strong)  
-  Instant feedback with actionable improvement suggestions  
-  Clean interactive UI built with Streamlit  

---

##  How It Works

The tool evaluates passwords using multiple security checks:

- Minimum length requirement (8+ characters)
- Uppercase letter presence
- Lowercase letter presence
- Numeric digit presence
- Special character presence
- Pattern detection using Regular Expressions

Each condition contributes to a final score, which determines the password strength level.

---

## 🛠️ Tech Stack

- Python  
- Streamlit  
- Regular Expressions (re)

---

## 📸 Demo

<img width="1066" height="795" alt="image" src="https://github.com/user-attachments/assets/8403aaba-96ce-4045-8efa-73f9fbc2d0ba" />
<img width="1068" height="566" alt="image" src="https://github.com/user-attachments/assets/d22fcde6-bf96-4e96-995c-20648f4019fe" />


---

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/an-rohit/Strong_Password_Detector.git

# Move into the project directory
cd Strong_Password_Detector

# Install dependencies
pip install streamlit

**streamlit run app.py**
