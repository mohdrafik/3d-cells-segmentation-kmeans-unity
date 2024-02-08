""" in the final save this file by the name data_process.py --> as it will be imported in the main_flask.py in server.
"""
import numpy as np
import pandas as pd
import scipy.io as sio
from sklearn.cluster import KMeans
import plotly.graph_objects as go
import json
import os
import time,datetime

# from interactive_plot3d import plot3d_yeastSegmentdata
# filename = 'data23'   # this was just for testing. disable it if using with flask web

def do_process(filename):  
    #  this argument "filename" is given from the flask-python script, to save with the given name and current timestamp in the unity sytem and visualize. 
    path = 'C:\\Users\\mrafik\\Desktop\\yeastcell\\yeastcell_rafik\\' # replace the path accordingly.
    dataMat = sio.loadmat(path+'Tomogramma_BuddingYeastCell.mat')
    print(dataMat.keys())    # dataMata is dictionary and  # print(dataMat.values()) 
    tomri = dataMat["Tom_RI"]
    # print("data type of tomri = ",tomri.dtype,", dimension of tomri = :", tomri.ndim,",  data type of tom = ",tomri.shape)
    data_array = tomri
    data_forcluster  = tomri.copy()
    print("starting the data clustering ")
    data_forcluster = data_forcluster.flatten().reshape(-1,1)   # flatten() --> convert 3D array to 1D array(row vector) 
    # and reshape(-1,1)  --> Reshapes the 1D array into a 2D array with a single column, 
    k = 8   # Number of clusters (you can adjust this)
    kmeans = KMeans(n_clusters=k,n_init=12)           # n_init=50 can put this also but slow down as higher iteration value.
    clusters = kmeans.fit_predict(data_forcluster)
    segmented_data = clusters.reshape(tomri.shape)

    for i in range(k):
        print(" i am in loop:\t",i)
        timestamp = time.time()
        filename = f'{filename}_{i}{str(timestamp).replace(".", "").replace(":", "")}.json'
        
        # these below two lines should be uncommented when, want to EXTRACT DATA in dictionary format key indices and value AND save data in the json file line 57  :   
        # segment_indices = np.argwhere(segmented_data == i) # Extract indices for the current segment
        # segment = data_array[segment_indices[:, 0], segment_indices[:, 1], segment_indices[:, 2]] # Extract the segment from the original data
        
        aux_array = np.zeros_like(segmented_data)
        aux_array[segmented_data == i]= 1
        segment_extracted = aux_array*data_array
        data = segment_extracted
        
        # <-------  below fun is called for the plotting -----------------
        # saved_plt_filename = 'segment'+str(i)
        # plot3d_yeastSegmentdata(data,saved_plt_filename)   
        # print("\n plot is generated from file: \n",saved_plt_filename,"\t and ",)

        # <------- Save the every only segment data values in a JSON file ----------------------------------------------
        # filename = filename+str(i)   # this was just for testing. disable it if using with flask web
        # data_list = data.tolist()
        data2save = { 
            "values": data.tolist()

        }
        
        json_data = json.dumps(data2save)   # serialize the python dictionary to json.
        
        # data_path = "E:\\project_flask_unity_test\\processed_datafile"
        data_path = "E:\\project_flask_unity_test\\pythonfile_forFlask\\pdata"
        complete_path = os.path.join(data_path,filename)
        with open(complete_path,'w') as json_file1:   
            json_file1.write(json_data)
            # json.dump(data2save, json_file1) 
            print("data processed and written in the file successfully.\n",filename)
        filename = 'pdata'  # this is to reset the filename for next loop basic name    


# ------- Save the segment to a JSON file with indices and values in dictionary format  <--------------------------------------------------------

#     segment_dict = {
#         'indices': segment_indices.tolist(),
#         'values': segment.tolist()
#     }
#     with open(f'segment_{i + 1}.json', 'w') as json_file:
#         json.dump(segment_dict, json_file)



# if __name__=="__main__":
#     do_process()

    