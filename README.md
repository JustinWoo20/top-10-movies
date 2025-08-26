# 🎬 Top 10 Movies Website

A Flask + SQLAlchemy web app that lets you build and manage your Top 10 Movies list. You can continue tracking past
10 movies as well if you wish.
Users can search for movies via the TMDb API
, add them to their list, give them a rating out of 10, rank them automatically, and update reviews.

This project was built as part of my portfolio to demonstrate backend development, database integration, and API usage.

## 🚀 Features

🔎 Search and add movies via TMDb API

📝 Rank your movies from 1 to 10 (automatic ordering)

✏️ Update rankings and add personal reviews

🗑️ Remove or replace movies dynamically

📱 Responsive interface with Bootstrap

🛠️ Tech Stack

Backend: Flask (Python)

Database: SQLite + SQLAlchemy ORM

Frontend: HTML, CSS, Bootstrap

API: TMDb API

## 📂 Project Structure
```top-10-movies/
│── images/           # Preview images
│── static/           # CSS
│── templates/        # Jinja2 HTML templates
│── main.py           # Flask app entry point
│── requirements.txt  # Project dependencies
│── README.md         # Documentation
```

⚙️ Setup & Installation

Clone the repository:
```
git clone https://github.com/JustinWoo20/top-10-movies.git
cd top-10-movies
```

Create a virtual environment and activate it:
```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

Install requirements:
```
pip install -r requirements.txt
```

Create a .env file and add your keys:
```
FLASK_APP=main.py
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
TMDB_API_KEY=your_api_key_here
```

Run the application:

flask run


Open the app in your browser:

http://127.0.0.1:5000

## 🖼️ Screenshots

### Homepage

![Homepage](images/home.png)

### Search Page
![Movie search page](images/movie_search.png)

### Results
![Results page](images/movie_selection.png)

### Edit Rating
![Edit movie rating](images/edit%20movie.png)

## 📚 What I Learned

This project pushed me out of my comfort zone and helped me grow as a developer. Some key takeaways:

Flask Forms & Routing → Created and processed forms for adding/editing movies, wired routes to database operations.

SQLAlchemy ORM → Implemented models and queries to store rankings, reviews, and details.

API Integration → Connected to TMDb API, parsed JSON, merged API results with local DB.

Automatic Ranking Logic → Built a system to reorder movies dynamically, maintaining a true “Top 10.”

Environment Variables → Moved API keys and secrets into .env files for security and clean code.

Debugging & Testing → Hardcoded test movies initially to confirm DB connectivity, then transitioned to dynamic data.

Version Control & Styling → Practiced professional Git usage and polished the project for portfolio readiness.

Overall, I learned how to take starter frontend files and build a fully functional, database-driven Flask application behind them.

## 🙏 Acknowledgements

This project was inspired by the 100 Days of Code: The Complete Python Pro Bootcamp by Angela Yu
. The starter files provided basic HTML templates and Bootstrap styling.

My contributions included:

Implementing Flask routes and forms for adding, editing, and deleting movies

Adding SQLAlchemy database functionality to store movie data

Building automatic ranking logic

Setting up environment variable support for API/secret keys

Applying Git styling and cleanup for a portfolio-ready project

Leaving a debug section (commented out) showing my initial testing process with hardcoded movies

### 📌 Future Improvements

Add user authentication so multiple people can have their own Top 10

Expand filtering/sorting options (genres, release year, etc.)

Deploy online via Render/Heroku for public access

Add dark mode 🎨

### 📜 License

MIT License – free to use, modify, and distribute.