from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return "hello world this is my first app on render";
if __name__=="_main_":
    app.run(host="0.0.0.0",part=5000)
