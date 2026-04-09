import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials , auth , firestore

load_dotenv()

app =Flask(__name__)
CORS(app)

cred = credentials.Certificate("ServiceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

#---API ROUTES--
@app.route('/api/register' , methods=['POST'])
def register():
    data = request.json
    if not data:
        return jsonify({"success" : False , "error": "No data provided"}), 400
    
    email = data.get('email')
    password = data.get('password')
    username = data.get('username')

    try:
        #create user in firebase authentication
        user = auth.create_user(email=email , password=password)

        #store extra user details in the firestore DB
        db.collection('users').document(user.uid).set({
            'username' : username,
            'email' : email,
            'role' : 'student',
            'created_at' : firestore.SERVER_TIMESTAMP

        })

        #return response is successful
        return jsonify({
            "success" : True,
            "message" : f"User {username} registered successfully!"
        }),201
    
    except Exception as e:
        return jsonify({"success" : False , "error" : str(e)}),400

if __name__ == '__main__':
    app.run(debug=True) 

