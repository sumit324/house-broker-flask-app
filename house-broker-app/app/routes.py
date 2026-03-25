from flask import Blueprint, render_template, request, redirect
from app.models import House
from app import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    houses = House.query.all()
    return render_template('index.html', houses=houses)

@main.route('/add', methods=['GET', 'POST'])
def add_house():
    if request.method == 'POST':
        title = request.form['title']
        location = request.form['location']
        price = request.form['price']

        new_house = House(title=title, location=location, price=price)
        db.session.add(new_house)
        db.session.commit()

        return redirect('/')

    return render_template('add_house.html')