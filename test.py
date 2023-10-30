from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello "


def fact(number):
    if (number == 0 or number==1 ):
        return 1
    # elif number == 2:
    #     return number*(number-1)
    else:
        return number*fact(number-1)
    
@app.route("/factorial/<int:number>")
def printfact(number):
    res = fact(number)
    # print(res)
    return f"factorial of number {number} is : {res}"


if __name__=="__main__":
    app.run(debug=True)
    
    
    

