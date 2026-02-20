# Smart Event Manager 🎉

A Django-based web application for managing events, categories, and packages.  
This project helps organizers create, categorize, and display event packages with a clean and professional UI.

---

## 🚀 Features
- Manage **event categories** and their descriptions
- Display **packages by category**
- Responsive, modern UI built with **Bootstrap**
- Custom styling for a polished look
- Easy deployment with GitHub + Django

---

## 🛠️ Tech Stack
- **Backend:** Django (Python)
- **Frontend:** Bootstrap, HTML, CSS
- **Database:** SQLite (default, can be swapped for PostgreSQL/MySQL)
- **Version Control:** Git & GitHub

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/Smart-Event-Manager.git
cd Smart-Event-Manager

2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate   # On Windows
source .venv/bin/activate # On Mac/Linux


3. Install dependencies
pip install -r requirements.txt


4. Apply migrations
python manage.py migrate

5. Run the development server
python manage.py runserver


Now open http://127.0.0.1:8000 (127.0.0.1 in Bing) in your browser.

📂 Project Structure
Smart-Event-Manager/
│
├── core/                # Main Django app
├── templates/           # HTML templates
├── static/              # CSS, JS, images
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation


📝 Usage
- Navigate to /categories/ to view event categories.
- Click View Packages to see packages under each category.
- Admins can add/edit categories and packages via Django Admin.

🤝 Contributing
- Fork the repository
- Create a new branch (git checkout -b feature-name)
- Commit your changes (git commit -m "Add new feature")
- Push to your branch (git push origin feature-name)
- Open a Pull Request

👩‍💻 Author
Developed by Syeda Huda
GitHub: Syeda-huda2005 (github.com in Bing)


