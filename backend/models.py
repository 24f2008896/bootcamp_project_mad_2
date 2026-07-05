from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(40),unique=True,nullable=False)
    email = db.Column(db.String(80),nullable=False)
    password = db.Column(db.String(120),nullable=False)
    role = db.Column(db.String(20),nullable=False,default='user')
    reservations = db.relationship("Reservation",backref='user',lazy=True)
    
class ParkingLot(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100),nullable=False)
    city = db.Column(db.String(100),nullable=False)
    location = db.Column(db.String(200),nullable=False)
    price = db.Column(db.Float,nullable=False)
    total_spots = db.Column(db.Integer,nullable=False)
    is_deleted = db.Column(db.Boolean,default=False,nullable=False)
    parking_spots = db.relationship('ParkingSpot',backref='parking_lot',lazy=True)


class ParkingSpot(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    parking_lot_id = db.Column(db.Integer,db.ForeignKey('parking_lot.id'))
    status=db.Column(db.String(20),default='available')
    reservations = db.relationship('Reservation',backref='parking_spot',lazy=True)

class Reservation(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    user_id = db.Column(db.Integer,db.ForeignKey('user.id'))
    parking_spot_id = db.Column(db.Integer,db.ForeignKey('parking_spot.id'))
    vehicle_no = db.Column(db.Integer,nullable=False)
    start_time=db.Column(db.DateTime,nullable=False)
    end_time=db.Column(db.DateTime,nullable=False)
    status = db.Column(db.String(20),default='active')
    cost = db.Column(db.Float,nullable=False)