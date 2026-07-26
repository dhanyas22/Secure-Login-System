from flask_sqlalchemy import SQLAlchemy

# Create the SQLAlchemy object
db = SQLAlchemy()

# User table
class User(db.Model):

    # Primary Key
    id = db.Column(db.Integer, primary_key=True)

    # Username
    username = db.Column(db.String(100), nullable=False)

    # Email (must be unique)
    email = db.Column(db.String(120), unique=True, nullable=False)

    # Password
    password = db.Column(db.String(255), nullable=False)

    # Display object in terminal
    def __repr__(self):
        return f"<User {self.username}>"
