import statistics

from flask import Flask, render_template, request, redirect, url_for
from bokeh.resources import INLINE

from analyze import calc_stats
from authors_dba import add_author, get_all_authors, update_author, get_author_by_id
from books_dba import init_db, add_book, get_all_books, get_stats_by_author, get_stats_by_year, get_all_years
from graph_generator import FileDataGrapherBokeh

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    return redirect(url_for("list_books"))


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        isbn = request.form["isbn"]
        title = request.form["title"]
        author = [a.strip() for a in request.form["author"].split(",")]
        if "" in author:
            author.remove("")
        year = request.form["year"]
        genre = [a.strip() for a in request.form["genre"].split(",")]
        if "" in genre:
            genre.remove("")
        try:
            add_book(isbn, title, author, year, genre)
            return redirect(url_for("list_books"))
        except Exception as e:
            print(str(e))
            return render_template("add_book.html", error=str(e))
    return render_template("add_book.html")


@app.route("/list", methods=["GET"])
def list_books():
    books = get_all_books()
    return render_template("list_books.html", books=books)


@app.route("/statistics", methods=["GET"])
def show_statistics():
    js_resources = INLINE.render_js()
    css_resources = INLINE.render_css()

    by_author = get_stats_by_author()
    by_year = get_stats_by_year()

    grapher = FileDataGrapherBokeh(None)

    bokehScript1, bokehDiv1 = grapher.plot_vbars_for_dict(
        dict(by_author),
        "Количество книг по авторам", "Автор", "Количество книг"
    )

    bokehScript2, bokehDiv2 = grapher.plot_vbars_for_dict(
        dict(by_year),
        "Количество книг по годам", "Год", "Количество книг"
    )
    years = get_all_years()
    print(years)
    year_stat = calc_stats(years)

    return render_template(
        "stats.html",

        by_author=get_stats_by_author(),
        by_year=get_stats_by_year(),
        by_books=get_all_books(),
        year_stats=year_stat,

        bokehScript1=bokehScript1, bokehDiv1=bokehDiv1,
        bokehScript2=bokehScript2, bokehDiv2=bokehDiv2,
        js_resources=js_resources,
        css_resources=css_resources
    )


@app.route("/add_author", methods=["GET", "POST"])
def add_a():
    if request.method == "POST":
        name = request.form["name"]
        year_of_birth = request.form["year_of_birth"]
        if year_of_birth == "":
            year_of_birth = None
        year_of_death = request.form["year_of_death"]
        if year_of_death == "":
            year_of_death = None
        add_author(name, year_of_birth, year_of_death)
        return redirect(url_for("authors"))
    return render_template("add_author.html")


@app.route("/list_author", methods=["GET"])
def authors():
    authors = get_all_authors()  # получить наверное по id
    return render_template("authors.html", authors=authors)


@app.route("/edit_author/<int:author_id>", methods=["GET", "POST"])
def edit_author(author_id):
    author = get_author_by_id(author_id)

    if request.method == "POST":
        name = request.form["name"]
        year_of_birth = request.form["year_of_birth"] or None
        year_of_death = request.form["year_of_death"] or None

        update_author(author_id, name, year_of_birth, year_of_death)
        return redirect(url_for("authors"))

    return render_template("edit_author.html", author=author)




if __name__ == "__main__":
    init_db()
    app.run(debug=True)
