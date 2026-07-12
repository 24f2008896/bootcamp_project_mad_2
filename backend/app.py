from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime,timedelta
from flask_caching  import Cache
from models import db, User, ParkingLot, ParkingSpot,Reservation
from werkzeug.security import generate_password_hash,check_password_hash
from flask_jwt_extended import JWTManager,create_access_token,jwt_required,get_jwt_identity,get_jwt

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #so that it does not behave slowly when modified
app.config['JWT_SECRET_KEY']='something_something'
app.config['JWT_VERIFY_SUB'] = False
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=1)
app.config['CACHE_TYPE'] = 'RedisCache'
app.config['CACHE_REDIS_URL']='redis://localhost:6379/0'

CORS(app)

db.init_app(app)
jwt = JWTManager(app)

cache = Cache(app)

@app.route('/api/create/parkingLot',methods=['POST'])
@jwt_required()
def create_parkingLot():
    if get_jwt().get('role') != 'admin':
        return jsonify({'message':'Admin access required'}),400
    data = request.get_json()
    parkingLot = ParkingLot(
        name=data['name'],
        city = data['city'],
        location = data['location'],
        price = data['price'],
        total_spots = data['total_spots']
    )
    db.session.add(parkingLot)
    db.session.commit()
    for i in range(data['total_spots']):
        parking_spot=ParkingSpot(parking_lot_id = parkingLot.id)
        db.session.add(parking_spot)
    db.session.commit()
    return jsonify({'message':'Parking lot created successfully'})


@app.route("/api/get/parkingLots",methods=['GET'])
# @cache.cached(timeout=60)
@jwt_required()
def get_lot_data():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required','role':get_jwt().get('role')}),400
    parkingLots = ParkingLot.query.all()
    data=[]
    for parkinglot in parkingLots:
        data_p={
            'id':parkinglot.id,
            'name':parkinglot.name,
            'city':parkinglot.city,
            'location':parkinglot.location,
            'price':parkinglot.price,
            'total_spots':parkinglot.total_spots
        }
        data.append(data_p)
    return jsonify(data)

@app.route('/api/update/parkinglot/<int:parkinglot_id>',methods=['PUT'])
@jwt_required()
def update_parking_lot(parkinglot_id):
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    parking_lot = ParkingLot.query.filter_by(id = parkinglot_id).first()
    if not parking_lot:
        return jsonify({'message':'Parking Lot is not found'}),400
    data = request.get_json()
    parking_lot.city = data.get('city',parking_lot.city)
    parking_lot.location = data.get('location',parking_lot.location)
    parking_lot.price = data.get('price',parking_lot.price)
    parking_lot.total_spots = data.get('total_spots',parking_lot.total_spots)

    db.session.commit()
    return jsonify({'message':'Parking lot updated successfully'}),200

@app.route('/api/delete/parkinglot/<int:parking_lot_id>',methods=['DELETE'])
@jwt_required()
def delete_parkinglot(parking_lot_id):
    if get_jwt().get('role') != 'admin':
        return jsonify({'message':'Admin access required'}),400
    parkinglot = ParkingLot.query.get(parking_lot_id)
    if not parkinglot or parkinglot.is_deleted:
        return jsonify({'message':'Parking Lot is not found'}),400
    parkinglot.is_deleted=True
    db.session.commit()
    return jsonify({'message':'Parking lot status is deleted'}),200

@app.route("/api/get-data",methods=['GET'])
@jwt_required()
def get_data():
    user_data = User.query.all()
    data=[]
    for user in user_data:
        d = {
            'id':user.id,
            'username':user.username,
            'email':user.email,
            'role':user.role
        }
        data.append(d)
    return jsonify(data)

@app.route("/api/get/parkinglots",methods=['GET'])
# @cache.cached(timeout = 60)
def user_lot_data():
    parkingLots = ParkingLot.query.all()
    data=[]
    for parkinglot in parkingLots:
        data_p={
            'id':parkinglot.id,
            'name':parkinglot.name,
            'city':parkinglot.city,
            'location':parkinglot.location,
            'price':parkinglot.price,
            'total_spots':parkinglot.total_spots
        }
        data.append(data_p)
    return jsonify(data)

@app.route('/api/user_reservation',methods=['POST'])
@jwt_required()
def user_reservation():
    if get_jwt().get('role')!='user':
        return jsonify({'message':'User access required'}),403
    data = request.get_json()
    lot = ParkingLot.query.get(data['selectedLot'])
    spot = ParkingSpot.query.filter_by(parking_lot_id = lot.id,status='available').first()
    if not spot:
        return jsonify({'message':'No parking spots available'}),403
    res = Reservation(
        user_id = get_jwt_identity(),
        vehicle_no = data['v_no'],
        start_time = datetime.strptime(data['start_time'],"%Y-%m-%dT%H:%M"),
        end_time = datetime.strptime( data['end_time'],"%Y-%m-%dT%H:%M"),
        status = 'active',
        parking_spot_id = spot.id,
        cost = ((datetime.strptime(data['end_time'],"%Y-%m-%dT%H:%M") - datetime.strptime(data['start_time'],"%Y-%m-%dT%H:%M")).total_seconds()/3600.0 )* lot.price
    )
    db.session.add(res)
    db.session.commit()
    spot.status = 'reserved'
    db.session.commit()
    return jsonify({'message':'Reservation successfull'}),200

@app.route('/api/user/my_reservation',methods=['GET'])
@jwt_required()
def my_reservation():
    user_id = get_jwt_identity()
    reservations = Reservation.query.filter_by(user_id=user_id).all()
    data = []
    for reservation in reservations:
        spot = ParkingSpot.query.get(reservation.parking_spot_id)
        lot = ParkingLot.query.get(spot.parking_lot_id)
        reservation_data={
            'id':reservation.id,
            'vehicle_number':reservation.vehicle_no,
            'start_time':reservation.start_time.isoformat(),
            'end_time':reservation.end_time.isoformat(),
            'status':reservation.status,
            'cost':reservation.cost,
            'parking_lot':{
                'id':lot.id,
                'name':lot.name,
                'city':lot.city,
                'location':lot.location,
                'price':lot.price
            }
        }
        data.append(reservation_data)
    return jsonify(data)

@app.route('/api/admin/reservations',methods=['GET'])
@jwt_required()
def admin_reservations():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access required'}),400
    reservations = Reservation.query.all()
    data = []
    for reservation in reservations:
        spot = ParkingSpot.query.get(reservation.parking_spot_id)
        lot = ParkingLot.query.get(spot.parking_lot_id)
        reservation_data = {
            'id':reservation.id,
            'user_name':User.query.get(reservation.user_id).username,
            'vehicle_number':reservation.vehicle_no,
            'start_time':reservation.start_time.isoformat(),
            'end_time':reservation.end_time.isoformat(),
            'status':reservation.status,
            'cost':reservation.cost,
            'spot_number':reservation.parking_spot_id,
            'parking_lot':{
                'id':lot.id,
                'name':lot.name,
                'city':lot.city,
                'location':lot.location,
                'price':lot.price
            }
        }
        data.append(reservation_data)
    return jsonify(data),200

@app.route('/api/user_reservations/<int:res_id>/release',methods=['PUT'])
@jwt_required()
def release_spot(res_id):
    u_id = get_jwt_identity()
    res = Reservation.query.get(res_id)
    if not res or res.status != 'active' or res.user_id!=u_id :
        return jsonify({'message':'Reservation not found or already release'}),400
    res.status = 'completed'
    db.session.commit()
    spot = ParkingSpot.query.get(res.parking_spot_id)
    spot.status = "available"
    db.session.commit()
    return jsonify({'message':'Reservation released successfully'}),200

@app.route('/api/admin/login',methods=['POST'])
def admin_login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    if user and check_password_hash(user.password,data['password']):
        access_token = create_access_token(identity=user.id,additional_claims={'role':user.role})
        return jsonify({'message':'Admin login successful','access_token':access_token}),200
    else:
        return jsonify({'message':'Invalid Admin Credentials'}),400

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
        access_token = create_access_token(identity=user.id,additional_claims={'role':user.role})
        return jsonify({'message':'Login successful','role':user.role,'data':{'username':user.username,'email':user.email, 'access_token':access_token}}),200
    else:
        return jsonify({'message':'Invalid username or password'}),401

@app.route('/api/export/reservation',methods=['POST'])
@jwt_required()
def export():
    from tasks import export_reservation_report
    user_id = get_jwt_identity()
    export_reservation_report.delay(user_id)
    return jsonify({'message':'Reservations report is getting generated and will be sent out in a while'})

@app.route('/api/user/summary',methods=['GET'])
@jwt_required()
def summary():
    user_id = get_jwt_identity()
    reservations = Reservation.query.filter_by(user_id=user_id).all()
    lot_summary={}
    for res in reservations: 
        spot = ParkingSpot.query.get(res.parking_spot_id)
        lot = ParkingLot.query.get(spot.parking_lot_id)
        if lot.name not in lot_summary:
            lot_summary[lot.name]={
                'total_reservations':0,
                'total_cost':0.0
            }
        lot_summary[lot.name]['total_reservations']+=1
        lot_summary[lot.name]['total_cost']+=res.cost
    lot_names = []
    lot_counts = []
    lot_costs = []
    for name,summary in lot_summary.items():
        lot_names.append(name)
        lot_counts.append(summary['total_reservations'])
        lot_costs.append(summary['total_cost'])
    total_spent = sum(summary['total_cost'] for summary in lot_summary.values())
    active_reservations = sum(1 for reservation in reservations if reservation.status=='active')
    completed_reservations = sum(1 for reservation in reservations if reservation.status=='completed')
    return jsonify({
        'lot_names':lot_names,
        'lot_counts':lot_counts,
        'lot_costs':lot_costs,
        'total_spent': total_spent,
        'active_reservations': active_reservations,
        'completed_reservations':completed_reservations,
        'total':len(reservations)
    }),200

@app.route('/api/admin/summary',methods=['GET'])
@jwt_required()
def admin_summary():
    if get_jwt().get('role')!='admin':
        return jsonify({'message':'Admin access requried'}),403
    reservations = Reservation.query.all()
    lot_summary={}
    for res in reservations: 
        spot = ParkingSpot.query.get(res.parking_spot_id)
        lot = ParkingLot.query.get(spot.parking_lot_id)
        if lot.name not in lot_summary:
            lot_summary[lot.name]={
                'total_reservations':0,
                'total_cost':0.0
            }
        lot_summary[lot.name]['total_reservations']+=1
        lot_summary[lot.name]['total_cost']+=res.cost
    lot_names = []
    lot_counts = []
    lot_costs = []
    for name,summary in lot_summary.items():
        lot_names.append(name)
        lot_counts.append(summary['total_reservations'])
        lot_costs.append(summary['total_cost'])
    total_spent = sum(summary['total_cost'] for summary in lot_summary.values())
    active_reservations = sum(1 for reservation in reservations if reservation.status=='active')
    completed_reservations = sum(1 for reservation in reservations if reservation.status=='completed')
    return jsonify({
        'lot_names':lot_names,
        'lot_counts':lot_counts,
        'lot_costs':lot_costs,
        'total_spent': total_spent,
        'active_reservations': active_reservations,
        'completed_reservations':completed_reservations,
        'total':len(reservations)
    }),200

if __name__=='__main__':
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username='admin').first():
            admin = User(username='admin',email='admin@gmail.com',password= generate_password_hash('admin'),role='admin')
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)