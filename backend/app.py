from flask import Flask, jsonify, request
from flask_cors import CORS
from models import db, User, ParkingLot, ParkingSpot,Reservation
from werkzeug.security import generate_password_hash,check_password_hash
from flask_jwt_extended import JWTManager,create_access_token,jwt_required,get_jwt_identity
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #so that it does not behave slowly when modified
app.config['JWT_SECRET_KEY']='something_something'
CORS(app)

db.init_app(app)
jwt = JWTManager(app)

@app.route("/api/data",methods=['GET'])
def get_data():
    data = {
        "message":"Hello from backend",
        'items':[1,2,3,4]
    }
    return jsonify(data)

@app.route('/api/register',methods=['POST'])
def register():
    data = request.get_json()
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message':'Username already exists'}),400
    user = User(
        username = data['username'],
        email=data['email'],
        password = generate_password_hash(data['password']),
        role = 'user'
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({'message':'User registered successfully'}),200

@app.route('/api/login',methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()

    if user and check_password_hash(user.password,data['password']):
        access_token = create_access_token(identity=user.id)
        return jsonify({'message':'Login successful','role':user.role,'data':{'username':user.username,'email':user.email, 'access_token':access_token}}),200
    else:
        return jsonify({'message':'Invalid username or password'}),401

if __name__=='__main__':
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username='admin').first():
            admin = User(username='admin',email='admin@gmail.com',password= generate_password_hash('admin'),role='admin')
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)