from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "EMI app"
<<<<<<< HEAD
<<<<<<< HEAD
@app.route("/borrower/edit")
def borrower():
    return "borrower"
@app.route("/repayment/edit")
def repayment():
    return "repayment"
@app.route("/default/edit")
def default():
    return "defaut/edit"
@app.route('/')
def profile_b():
    return "profile_borrow"
=======
@app.route('/user register for us')
=======
@app.route('/user register for me')
>>>>>>> parent of efd7cb1 (validate)
def register();
return "user registered successfully"
>>>>>>> parent of 39d03fd (update repayment edit)
if __name__ == ' main ':
    app.run(debug =True)
    