from flask import Flask, make_response
from flask_migrate import Migrate

from models import *

#instantiate a flask app
app = Flask(__name__)

#configure the app
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#Initialize migrations
migrate = Migrate(app, db)

db.init_app(app)

# Define Routes here

if __name__ == '__main__':
    app.run(port=5555, debug=True)
