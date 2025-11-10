# Django-based-AI-Chatbot
A Django-based AI chatbot powered by Google Gemini API, featuring real-time chat, smooth animations, and a modern responsive UI.
=======
💬 AI Chatbot (Django + Google Gemini)

This is my custom Django-based AI Chatbot powered by Google’s Gemini API, built for real-time chatting with a modern, responsive design and smooth animations. I made it to explore how AI chat interfaces work behind the scenes and to practice integrating powerful AI models into web apps.

Django 5.2.8

Python 3.11

Gemini 2.5-Flash



🚀 Main Features

🤖 AI Responses with Gemini 2.5 Flash
Smart, real-time AI answers using Google’s latest model.

💬 Live Chat (No Reloads)
Messages send and appear instantly via AJAX.

🎨 Modern Interface
Clean layout with TailwindCSS gradients and soft animations.

⌨️ Typing Indicator
Dynamic “Bot is typing…” animation for realism.

🕒 Timestamps
Each message shows when it was sent.

📱 Fully Responsive
Looks great on both desktop and mobile.

🔒 CSRF Protection
Secure by default with Django’s built-in CSRF handling.


🧰 Requirements

You’ll need the following before running it (tested on macOS):

Python 3.11+

pip

Google Gemini API Key → Get it here


⚙️ Setup (Mac)
Step 1: Create Virtual Environment
python3 -m venv venv
source venv/bin/activate

Step 2: Install Dependencies
pip install --upgrade pip
pip install django python-dotenv google-genai


Or if you have a requirements.txt file:

pip install -r requirements.txt

Step 3: Add Your Gemini API Key

Create a .env file in the root folder:

GEMINI_API_KEY=your_actual_api_key_here

Step 4: Migrate Database
python manage.py migrate

Step 5: Run the Server
python manage.py runserver


Now open your browser and go to 👉
http://127.0.0.1:8000/

Chat with your AI assistant!

💡 Example Prompts

Try sending:

“Hi! How are you?”

“Tell me a joke”

“Explain black holes simply”

“Write a short poem about coding”

🧩 Project Structure
ai_chatbot_project/
├── ai_chatbot_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── chatbot/
│   ├── templates
│   │   ├──chat.html
│   │   └──auth
│   │       ├──login.html
│   │       └──signup.html
│   ├── static/css/style.css
│   ├── views.py
│   └── urls.py
├── manage.py
├── .env
└── README.md

🧠 Tech Stack

Backend: Django 5.2.8

AI Model: Google Gemini 2.5 Flash

Frontend: HTML, TailwindCSS, JavaScript

Environment: Python 3.11

🔧 Customization
Use a Different Gemini Model

In chatbot/views.py:

response = client.models.generate_content(
    model='gemini-2.5-pro',  # switch to pro for deeper responses
    contents=user_message
)

Change UI Theme

You can easily edit the gradient colors or layout inside
chatbot/templates/chat.html and style.css.

🧱 Future Ideas

Save conversation history

Add user authentication

Multiple chat sessions

Export chat logs

Voice input/output

🛡️ Security Notes

Never upload your .env file to GitHub

Your .gitignore should already exclude it

Keep your API key secret

The included Django server is for development only

🧩 Troubleshooting
python3: command not found

Install Python:

brew install python3

ModuleNotFoundError: No module named 'django'

Make sure your venv is activated and reinstall:

source venv/bin/activate
pip install django python-dotenv google-genai

API Key Issues

Check .env formatting (no quotes/spaces)

Restart the server after editing .env

📜 License

Free for personal or educational use.

🧑‍💻 Developer

Built by Wajihullah — a student passionate about AI, coding, and web development.

Enjoy chatting with your personal AI assistant! 🚀
>>>>>>> 603e03c (Initial commit - Django AI Chatbot)
