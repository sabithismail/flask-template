#!/usr/bin/env python3


from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "your-secret-key-change-this"

# ── ROUTES ────────────────────────────────────────────────────────────────────
@app.route("/")
def home():
    features = [
        {"icon": "🚀", "title": "Fast",    "desc": "Built with Flask — lightweight and quick."},
        {"icon": "🎨", "title": "Clean",   "desc": "Minimal, modern design ready to customize."},
        {"icon": "🔧", "title": "Modular", "desc": "Easy to extend with new routes and features."},
    ]
    return render_template("index.html", features=features)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name    = request.form.get("name", "").strip()
        email   = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        if name and email and message:
            flash(f"Thanks {name}! Your message has been received. ✔", "success")
        else:
            flash("Please fill in all fields.", "error")
        return redirect(url_for("contact"))
    return render_template("contact.html")

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

# ── RUN ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)