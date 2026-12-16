from flask import Flask , request, render_template,jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()  

mongo_uri=os.getenv('mongo_uri')


client = MongoClient(mongo_uri)
db = client.test1 #database named test1

collection = db['Flask_tutorial'] 


app=Flask(__name__)

@app.route('/') # route for home page
def home():
    
    return render_template('indexs.html')

@app.route('/submit' , methods=['POST']) 
def submit():

    try:
        form_data = dict(request.form)

        # Check that none of the fields are blank
        if not form_data.get('name') or not form_data.get('email') or not form_data.get('age'):
            return render_template('indexs.html', error="Please fill in all fields!")

        collection.insert_one(form_data)
        return ("DATA SUBMITTED SUCCESSFULLY")

    except Exception:
        return render_template('indexs.html', error="Error: " + str(Exception))

if __name__=='__main__':#helps starting the server
    app.run(debug=True , port=5002)