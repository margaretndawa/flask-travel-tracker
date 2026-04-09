from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cities.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Visit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    town = db.Column(db.String(100))
    visit_date = db.Column(db.String(50))


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        town = request.form.get("town")
        visit_date = request.form.get("visit_date")

        if town and visit_date:
            visit = Visit(town=town, visit_date=visit_date)
            db.session.add(visit)
            db.session.commit()

        return redirect("/")

    visits = Visit.query.all()

    for visit in visits:
        try:
            date_obj = datetime.strptime(visit.visit_date, "%Y-%m-%d")
            visit.formatted_date = date_obj.strftime("%d.%m.%Y")
        except:
            visit.formatted_date = visit.visit_date

    return render_template("index.html", visits=visits)


@app.route("/clear", methods=["POST"])
def clear():
    Visit.query.delete()
    db.session.commit()
    return redirect("/")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)