from flask import Flask,jsonify,send_from_directory,send_file,render_template
import os
import time,datetime
import json 

from data_process import do_process

app = Flask(__name__)

@app.route("/")
def home():
   #  return   "<div> <h1> welcome to the remote server to process the yeast cell raw data files and sending the processed files to client(UNITY) !!! Please click on this button to access details code</h1> <button style='text-align:center;background-color: #007bff; color: #ffffont-size: 12px; border: none; padding: 10px 20px;cursor: pointer; '><a href='http://150.145.92.193:3080/mrafi'>Click</a></button></div>"
   return  render_template('index.html')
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
   shared_path = "E:\\project_flask_unity_test\\pythonfile_forFlask\\pdata"
   # shared_path = "E:\\project_flask_unity_test\\pythonfile_forFlask\\pdata"
   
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

@app.route("/tomogramsmat/<string:id>",methods = ['GET'])
def getmattomogram(id):
    path = "E:\\project_flask_unity_test\\matdata\\"
    existing_JsonAllClustfilemname = "file_information.json"  
   #  message = ""
    filenamewithsepcificid = f'filewithID_{id}.json'  
    print("payload for matfile in Json file as per id requested by client: ",filenamewithsepcificid)
    pathtofile = os.path.join(path,filenamewithsepcificid)
    pathToJson_allCluster = os.path.join(path+existing_JsonAllClustfilemname)
    with open(pathToJson_allCluster, 'r') as f1:
        datacontnt = json.load(f1)
        currentJsonContent = datacontnt['result'][int(id)-1]  
      #   message =  currentJsonContent.keys() 
        with open(pathtofile, 'w') as f2:
            json.dump(currentJsonContent, f2, indent=4)
            # content2Id = json.dump(currentJsonContent, f2, indent=4)
            
        desiredfilename = datacontnt['result'][int(id)-1]['filename']  
        print("just to check the name of the file:",desiredfilename)
        pathMainFile = desiredfilename+'.mat'
        print("just to check the name of the file:",pathMainFile)
   #  mainFilepath ="E:\\project_flask_unity_test\\matdata"      
    return (send_from_directory(path,pathMainFile, as_attachment=True))
   #  return (send_from_directory(mainFilepath,pathMainFile, as_attachment=True),currentJsonContent)
    



if __name__== "__main__":
   app.run(host='0.0.0.0', port=5000) # Make the server accessible from other systems
   app.run(debug=True)   # flask --app test.py run --debug :this Command we can run from the terminal.
   
# @app.route("/get_value", methods=['POST','GET'])
# def get_value():
   
#    shared_path = "project_flask_unity_test\\file_information.json"

#     # Check if the request contains JSON data
#    if shared_path.is_json:
#         # Access JSON data using request.json
#         data = shared_path.json
        
#         # Check if the key 'key_to_read' exists in the JSON data
#         if 'id' in data:
#             # Read the value corresponding to the key 'key_to_read'
#             value = data['filename']
#             return jsonify({'value': value})
#         else:
#             return jsonify({'error': 'Key not found'}), 400
#    else:
#        return jsonify({'error': 'Request must contain JSON data'}), 400

# if __name__== "__main__":
#    app.run(host='0.0.0.0',port=5000) 