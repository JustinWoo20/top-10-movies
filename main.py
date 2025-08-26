from flask import Flask, render_template, redirect, url_for, request
from flask.cli import with_appcontext
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects.mysql import VARCHAR
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import requests
import os
from dotenv import load_dotenv

load_dotenv()

MOVIE_DB_API = os.getenv("MOVIEDBAPIKEY")
MOVIE_DB_TOKEN = os.getenv("MOVIEDBTOKEN")
movie_db_search_movie_url = "https://api.themoviedb.org/3/search/movie"
movie_db_id_url = "https://api.themoviedb.org/3/movie/"
headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {MOVIE_DB_TOKEN}",
}

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get("SECRET_KEY", "dev-key")
Bootstrap5(app)

class Base(DeclarativeBase):
    pass
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///my-top-ten-movies.db"
db = SQLAlchemy(model_class=Base)
db.init_app(app)

# Make the database
class Movie(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=True)
    description: Mapped[str] = mapped_column(String(500), nullable=True)
    rating: Mapped[float] = mapped_column(Float, nullable=True)
    ranking: Mapped[int] = mapped_column(Integer, nullable=True)
    review: Mapped[str] = mapped_column(String(500), nullable=True)
    img_url: Mapped[str] = mapped_column(String(500), nullable=True)

with app.app_context():
    db.create_all()

##########Forms#######################################################################
class RateMovieForm(FlaskForm):
    rating = StringField("Your rating out of 10.", validators=[DataRequired()])
    review = StringField("Please leave a review", validators=[DataRequired()])
    submit = SubmitField("Done")

class NewMovieForm(FlaskForm):
    title = StringField("Movie Title", validators=[DataRequired()])
    submit = SubmitField("Done")
#######################################################################################

###########Code for manually adding new movies, only run once per movie if not using website#################
# new_movie = Movie(
#     title=
#     year=
#     description=
#     rating=
#     ranking=
#     review=
#     img_url=
# )
#
# with app.app_context():
#     db.session.add(new_movie)
#     db.session.commit()
######################################################################

@app.route("/")
def home():
    result = db.session.execute(db.select(Movie).order_by(Movie.rating.desc()))
    movies = result.scalars().all()
    rank = 1
    for movie in movies:
        movie.ranking = rank
        rank += 1
    db.session.commit()
    return render_template("index.html", movies=movies)

# Edit Movies
@app.route("/edit", methods=["GET", "POST"])
def edit():
    form = RateMovieForm()
    movie_id = request.args.get("id")
    movie = db.get_or_404(Movie, movie_id)
    if form.validate_on_submit():
        movie.rating = float(form.rating.data)
        movie.review = form.review.data
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("edit.html", movie=movie, form=form)

# Delete movies
@app.route("/delete")
def delete():
    movie_id = request.args.get("id")
    movie_to_delete = db.get_or_404(Movie, movie_id)
    db.session.delete(movie_to_delete)
    db.session.commit()
    return redirect(url_for("home"))

# Add new movies
@app.route("/add", methods=["POST", "GET"])
def add():
    form = NewMovieForm()
    if form.validate_on_submit():
        movie_title = form.title.data
        response = requests.get(params={"api_key": MOVIE_DB_API, "query": movie_title}, url=movie_db_search_movie_url, headers=headers)
        data = response.json()["results"]
        return render_template("select.html", options=data)
    return render_template("add.html", form=form)

# Get movie data from 'movie database' website
@app.route("/find")
def find_movie():
    movie_api_id = request.args.get("id")
    if movie_api_id:
        response = requests.get(f"{movie_db_id_url}{movie_api_id}", params={"api_key": MOVIE_DB_API}, headers=headers)
        new_data = response.json()
        print(new_data)
        new_movie = Movie(
        title=new_data["title"],
        year=new_data["release_date"].split("-")[0],
        img_url=f"https://image.tmdb.org/t/p/original/{new_data['poster_path']}",
        description=new_data["overview"],
        )
        db.session.add(new_movie)
        db.session.commit()
        return redirect(url_for("edit", id=new_movie.id))

if __name__ == '__main__':
    app.run(debug=True)
