from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return "EMI app"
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
if __name__ == ' main ':
    app.run(debug = True)
    