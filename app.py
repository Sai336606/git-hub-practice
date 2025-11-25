from flask import Flask

app=Flask(__name__)

@app.route("/")
def index():
     return{
          "status":"Sucsess",
          "date":{
               "regno":2412202,
               "Name":"Sai"
          }
     }

@app.route("/homepage")
def home():
     return {"message": "Welcome to Home page"}

if __name__=="__main__":
     app.run(debug="True")


     