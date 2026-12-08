from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "EMI app"
@app.route('/user register for me')
def register();
return "user registered successfully"
if __name__ == ' main ':
    app.run(debug =True)
    