from flask import Flask, request, render_template
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()   #it takes the variables from the env file and loads into your python code

mongo_uri=os.getenv('mongo_uri')


client = MongoClient(mongo_uri)
db = client.todolist 

collection = db['repo_git'] #database has a collection , and this will store all our data


app = Flask(__name__)



@app.route('/') # route for home page
def home():
    return render_template('todopage.html')  #used to find the html file,read it and sends back to the browser

@app.route('/submit' , methods=['POST']) #passes data from frontend to backend
def submit():
   

    #instead we will create a dictonary
    form_data=dict(request.form) #as it returns string only, thats why used dict
    collection.insert_one(form_data) #it tells to put one new item in the collection->db
    return 'DATA SUBMITTED SUCCESSFULLY'



if __name__=='__main__':#helps starting the server
    app.run(debug=True , port=5003)