from flask import Flask, request, render_template
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()   #it takes the variables from the env file and loads into your python code

mongo_uri=os.getenv('mongo_uri')


# mongo_uri = "mongodb+srv://dummy:1234@tram.uw6gjqf.mongodb.net/"    #sensitive info(credentuals stored in .env file)
#should not be stored in code, only in env file
client = MongoClient(mongo_uri)
db = client.test #database named test

collection = db['Flask_tutorial'] #database has a collection , and this will store all our data


app = Flask(__name__)



# @app.route('/') # route for home page
# def home():
#     return ("Hello guys\nhow are you")


# @app.route('/second')#for the second page
# def second():
#     return("this is the second page")

# @app.route('/api/<name>') #when fetching the data from the client(which is the browser1)
# def fruit(name):
#     print(name)
#     return("Welcome")

# @app.route('/api') #when fetching datawith the help of JSON
# def student():
#     name=request.values.get('name')
#     age=request.values.get('age')

#     result = {
#         'name':name,
#         'age':age
#     }
#     return (result)

@app.route('/') # route for home page
def home():
    day_week=datetime.today().strftime('%A')
    print(day_week)
    return render_template('index.html', day_of_week=day_week)  #used to find the html file,read it and sends back to the browser

@app.route('/submit' , methods=['POST']) #passes data from frontend to backend
def submit():
    # name=request.form.get('name')
    # email=request.form.get('email') #you can do this way also but it is not a good practice

    #instead we will create a dictonary
    form_data=dict(request.form) #as it returns string only, thats why used dict
    collection.insert_one(form_data) #it tells to put one new item in the collection->db
    return 'DATA SUBMITTED SUCCESSFULLY'



if __name__=='__main__':#helps starting the server
    app.run(debug=True , port=5001)