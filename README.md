
# 🍳 AI Kitchen Assistant

An AI-powered cooking assistant that helps users turn available ingredients into personalized recipes using Google Gemini AI.

## ✨ Features

- 📸 Upload food images to identify available ingredients.
- 🤖 AI-powered ingredient recognition using Gemini Vision.
- 🥗 Personalized recipes based on dietary preferences.
- ⏱️ Recipe suggestions based on cooking time.
- 📝 Manual ingredient input.
- 🍲 Displays ingredients, quantities, missing ingredients and step-by-step cooking instructions.
- 💬 Persistent conversation history using SQLite.
- 🔄 Reopen previous conversations.

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- SQLite
- Pillow

## 📁 Project Structure

AI-Kitchen-Assistant/
├── app.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md

## ⚙️ Installation and Setup

### 1. Clone the repository

git clone https://github.com/Ambika-200/AI-Kitchen-Assistant.git

### 2. Navigate to the project directory

cd AI-Kitchen-Assistant

### 3. Create a virtual environment

python -m venv .venv

### 4. Activate the environment (Windows)

.venv\Scripts\activate

### 5. Install dependencies

pip install -r requirements.txt

### 6. Configure Gemini API Key

Create a folder named `.streamlit` and inside it create `secrets.toml`.

Add:

GEMINI_API_KEY = "your_gemini_api_key"

Never upload your actual API key.

### 7. Run the application

streamlit run app.py

## 🔐 Security

API credentials and local database files are excluded from version control using `.gitignore`.

## 👩‍💻 Author

Ambika M

GitHub: https://github.com/Ambika-200

## 📸 Application Screenshots

### Home Page
![AI Kitchen Assistant Home Page](screenshots/home.png)

### AI-Generated Recipe Results
![AI Recipe Results](screenshots/recipe-results.png)
