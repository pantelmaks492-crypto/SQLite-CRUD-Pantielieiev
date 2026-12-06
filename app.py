from flask import Flask, abort, redirect, render_template, request, url_for
import database_connector as db

app = Flask(__name__)
STATUSES = ("Заплановано", "Читаю", "Прочитано")
db.create_db_table()


@app.get("/")
def index():
    return render_template("index.html", books=db.get_all_items())


@app.route("/add", methods=["GET", "POST"])
@app.route("/edit/<int:item_id>", methods=["GET", "POST"])
def book_form(item_id=None):
    book = {} if item_id is None else db.get_item_by_id(item_id)
    if book is None:
        abort(404)
    if request.method == "GET":
        return render_template("form.html", book=book, statuses=STATUSES, item_id=item_id)

    book = {field: request.form.get(field, "").strip()
            for field in ("title", "author", "genre", "year", "status")}
    year = book["year"]
    if (
        not all(book.values())
        or not (year.isascii() and year.isdecimal() and len(year) <= 4)
        or not 1 <= int(year) <= 9999
        or book["status"] not in STATUSES
    ):
        return render_template(
            "form.html", book=book, statuses=STATUSES, item_id=item_id,
            error="Заповни всі поля, вибери статус і введи рік від 1 до 9999.",
        ), 400

    book["year"] = int(year)
    if item_id is None:
        db.insert_item(book)
    elif not db.update_item(item_id, book):
        abort(404)
    return redirect(url_for("index"))


@app.post("/delete/<int:item_id>")
def delete(item_id):
    if not db.delete_item(item_id):
        abort(404)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run()
