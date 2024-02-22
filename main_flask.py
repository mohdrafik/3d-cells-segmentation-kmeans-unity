from flask import Flask,jsonify,send_from_directory
import os
import time,datetime
import json 

from data_process import do_process

app = Flask(__name__)

@app.route("/")
def home():
    def print():
      return "message jsut to test before the return statement on the cliend side if i am not getting this information or not!!!"
    return   "<h1>  welcome to the remote server to process the yeast cell raw data files , </h1>"

"""## ---------------> this app process is commented, these code of lines are working to cluster the yeast data and creating the clustered files in .json format.
# as of now we don't need this. so we are commentin these end point (@app.route("/process" , methods =['GET'])) and functions(def process(): and thsi function defined under the file: data_process.py) defined under it. 
"""
"""
@app.route("/process" , methods =['GET'])
def process():
   # timestamp = time.time()
   # filename = f'data_{str(timestamp).replace(".", "").replace(":", "")}.json'
   filename='pdata'  # processed data
   do_process(filename)
   return jsonify({'message': f'data processed and File with name> {filename} generated successfully'})
"""

"""
now time to access another endpoint automatically just after the process if found message:
then end point which will be fetch data files from the loaction where it is saved.
"""
@app.route("/tomograms", methods=['GET'])
def gettomograms():
# def tomograms():
   shared_path = "E:\\project_flask_unity_test\\pythonfile_forFlask\\pdata"

   files = os.listdir(shared_path)
   # print("list of files ---> ",files)

   if not files:
      return jsonify({'error': 'No files found in the directory!!'})
   
   # Get the latest file in the shared directory
   # print()
   latest_file = files[-1]   # end_index = -7  # 7th index from the last , now it will 
   # latest_file = max(files, key=os.path.getctime)
   # print(os.path.getctime(shared_path))
   print("\n name of the last files:",latest_file)

   return send_from_directory(shared_path, latest_file, as_attachment= True)

   # latest_file = max(os.listdir(shared_path), key=os.path.getctime)
   # return send_from_directory(shared_path, latest_file, as_attachment=True)

if __name__== "__main__":
   app.run(host='0.0.0.0',port=5000)  # Make the server accessible from other systems
   #  app.run(debug=True)   # flask --app test.py run --debug :this Command we can run from the terminal.
   