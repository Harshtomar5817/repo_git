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



@app.route('/')
def home():
    n = request.args.get('n', default=0, type=int)
    return render_template('todopage.html', n=n) #used to find the html file,read it and sends back to the browser

@app.route('/submit' , methods=['POST']) #passes data from frontend to backend
def submit():
   
    items = request.form.getlist('Itemlist')              # all item names
    requirements = request.form.getlist('Itemrequirement')
    ids = request.form.getlist('Itemid')                    # all item IDs
    uuids = request.form.getlist('Itemuuid')                # all item UUIDs
    hashes = request.form.getlist('Itemhash')     # all requirements

    for i in range(len(items)):
        data = {
            'Itemid': ids[i],
            'Itemuuid': uuids[i],
            'Itemhash': hashes[i],
            'Itemlist': items[i],
            'Itemrequirement': requirements[i]
        }
        collection.insert_one(data)

    return 'DATA SUBMITTED SUCCESSFULLY'



if __name__=='__main__':#helps starting the server
    app.run(debug=True , port=5003)