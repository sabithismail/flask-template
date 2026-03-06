# 🌐 Flask Starter Template

A clean, minimal Flask starter template with navigation, contact form, and responsive design.
The perfect starting point for any Flask web project!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **3 pages** | Home, About, Contact |
| **Base template** | Jinja2 inheritance — one navbar for all pages |
| **Contact form** | POST form with flash messages |
| **Responsive CSS** | Clean grid layout, works on mobile |
| **404 page** | Custom error page |
| **Active nav** | Highlights current page in navbar |

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## 🚀 How to Run

```bash
python app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
flask-starter-template/
├── app.py               ← main Flask app
├── requirements.txt
├── templates/
│   ├── base.html        ← shared navbar + layout
│   ├── index.html       ← home page
│   ├── about.html       ← about page
│   ├── contact.html     ← contact form
│   └── 404.html         ← error page
└── static/
    ├── css/style.css    ← all styles
    └── js/main.js       ← auto-hide alerts
```

---

## 🌱 Ideas to Extend

- [ ] Add a database with SQLite
- [ ] Add user login with Flask-Login
- [ ] Deploy to Heroku or Render

---

## 📄 License

MIT — free to use, modify, and share.