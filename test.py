from flask import Flask,render_template,jsonify
import random
app = Flask(__name__)

@app.route("/")
def home():
    # return render_template('index.html')
    # return  " <h1>  hello, welcome to the open web flask server  </h1> "
    data1 = {"factorialofnumber": " hello, welcome to the open web flask server "}
    return jsonify(data1)


def fact(number):
    if (number == 0 or number==1 ):
        return 1
    # elif number == 2:
    #     return number*(number-1)
    else:
        return number*fact(number-1)
# number = random.randint(1,10)
@app.route("/factorial/<int:number>",methods=['GET'])
def printfact(number):
# @app.route("/factorial/", methods=['GET'])
# def printfact(number=random.randint(1,10)):
    res = fact(number)
    def lenfact(n):
        count=1
        while (n/10 > 1):
            count=count+1
            n = n/10
        return count
        # print("no of digits: ",count)

    nodigits = lenfact(res)
    data = {f"factorialofnumber": res,"length":nodigits}
    # with open('datafile.json','w') as f:
    #     json.dump(data,f)
    return jsonify(data)    
    # return  f" <h2> factorial of number {number} is : <strong> {res} </strong> </h2>"
    # return render_template('index.html',res =res,number = number)


if __name__=="__main__":
    # app.run(debug=True)   # flask --app test.py run --debug :this Command we can run from the terminal.
    app.run(host='0.0.0.0',port=5000)  # Make the server accessible from other systems