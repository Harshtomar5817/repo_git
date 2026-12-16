from flask import Flask, jsonify
import json

app=Flask(__name__)

def readfile():
    f=open('data.json','r')
    data = json.load(f)
    f.close()
    return data
    

@app.route('/api')
def home():
    data = readfile()
    return jsonify(data)

if __name__=="__main__":
    app.run(debug=True,port=5001)