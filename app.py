from flask import Flask, render_template, request, redirect
import datetime

app = Flask(__name__)

BOOK_FILE = "library_books.txt"

books_dict = {}


# Load books from file
def load_books():
    global books_dict
    books_dict = {}

    ID = 101

    with open(BOOK_FILE, "r") as bk:
        content = bk.readlines()

    for line in content:
        books_dict[str(ID)] = {
            "books_title": line.strip(),
            "lender_name": "",
            "Issue_date": "",
            "Status": "Available"
        }
        ID += 1


load_books()


@app.route("/")
def home():
    return render_template("index.html", books=books_dict)


@app.route("/issue", methods=["GET", "POST"])
def issue_book():

    if request.method == "POST":

        book_id = request.form["book_id"]
        user_name = request.form["user_name"]

        if book_id in books_dict:

            if books_dict[book_id]["Status"] == "Available":

                current_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                books_dict[book_id]["lender_name"] = user_name
                books_dict[book_id]["Issue_date"] = current_date
                books_dict[book_id]["Status"] = "Not Available"

        return redirect("/")

    return render_template("issue.html")


@app.route("/add", methods=["GET", "POST"])
def add_book():

    if request.method == "POST":

        new_book = request.form["book_name"]

        with open(BOOK_FILE, "a") as bk:
            bk.write(f"{new_book}\n")

        new_id = str(int(max(books_dict.keys())) + 1)

        books_dict[new_id] = {
            "books_title": new_book,
            "lender_name": "",
            "Issue_date": "",
            "Status": "Available"
        }

        return redirect("/")

    return render_template("add.html")


@app.route("/return", methods=["GET", "POST"])
def return_book():

    if request.method == "POST":

        book_id = request.form["book_id"]

        if book_id in books_dict:

            books_dict[book_id]["lender_name"] = ""
            books_dict[book_id]["Issue_date"] = ""
            books_dict[book_id]["Status"] = "Available"

        return redirect("/")

    return render_template("return.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)