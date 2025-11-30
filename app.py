from flask import Flask, render_template, request, redirect
import json, os

app = Flask(__name__)

BOOK_FILE = os.path.join(os.path.dirname(__file__), "book.json")

# Load Books
def load_books():
    try:
        if os.path.exists(BOOK_FILE):
            with open(BOOK_FILE, "r") as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading books: {e}")
    return []

# Save Books
def save_books(data):
    try:
        with open(BOOK_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Error saving books: {e}")

@app.route("/")
def home():
    books = load_books()
    return render_template("home.html", books=books)

@app.route("/search", methods=["GET", "POST"])
def search():
    result = []
    if request.method == "POST":
        query = request.form.get("query", "").lower()
        books = load_books()
        result = [b for b in books if query in b["title"].lower()]
    return render_template("search.html", result=result)

@app.route("/login", methods=["GET", "POST"])
def login():
    # No authentication required - simple dummy login
    if request.method == "POST":
        return redirect("/")
    return render_template("login.html")

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()
        if not title or not author or not year:
            return render_template("add_book.html", error="All fields are required.")
        books = load_books()
        books.append({"title": title, "author": author, "year": year})
        save_books(books)
        return redirect("/")
    return render_template("add_book.html")

if __name__ == "__main__":
    app.run(debug=True)