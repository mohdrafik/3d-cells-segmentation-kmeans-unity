import numpy as np
import pandas as pd
import scipy.io as sio
from sklearn.cluster import KMeans
# import plotly.graph_objects as go
import json
import os
import time,datetime
from scipy.io import savemat

# from interactive_plot3d import plot3d_yeastSegmentdata
# filename = 'data23'   # this was just for testing. disable it if using with flask web

def cluster_savemat(path,filename):
    
    #  this argument "filename" is given from the flask-python script, to save with the given name and current timestamp in the unity sytem and visualize.
    # pathoFMatfile = input("enter the mat source file path:") 
    path = 'C:\\Users\\mrafik\\Desktop\\yeastcell\\yeastcell_rafik\\' # replace the path accordingly.
    # path = 'C:\\Users\\mrafik\\Desktop\\yeastcell\\yeastcell_rafik\\' # replace the path accordingly.
    sourceFileRawData_Name = 'Tomogramma_BuddingYeastCell.mat'
    dataMat = sio.loadmat(path+sourceFileRawData_Name)
    print(dataMat.keys())    # dataMata is dictionary and  # print(dataMat.values()) 
    tomri = dataMat["Tom_RI"]
    # print("data type of tomri = ",tomri.dtype,", dimension of tomri = :", tomri.ndim,",  data type of tom = ",tomri.shape)
    data_array = tomri
    data_forcluster  = tomri.copy()
    print("starting the data clustering ")
    data_forcluster = data_forcluster.flatten().reshape(-1,1)   # flatten() --> convert 3D array to 1D array(row vector) 
    # and reshape(-1,1)  --> Reshapes the 1D array into a 2D array with a single column, 
    k = 8   # Number of clusters (you can adjust this)
    kmeans = KMeans(n_clusters=k,n_init=20)           # n_init=50 can put this also but slow down as higher iteration value.
    clusters = kmeans.fit_predict(data_forcluster)
    segmented_data = clusters.reshape(tomri.shape)

    # with open(complete_path_cluster_Data_Information, 'w') as clustered_json_file:
    results = []    # to save the information and append in each loop.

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
        
        # create the med filename list and copy one by one in the json filename 
        # medfilename = ['','','','','',''] 
        formax_min_data = data.copy()
        resolution_x = formax_min_data.shape[1]
        resolution_y = formax_min_data.shape[2]
        resolution_z = formax_min_data.shape[0]
        # if i == 0:
        formax_min_data = formax_min_data.flatten()
        formax_min_dataGreatThenZero = formax_min_data[formax_min_data>0]
        # else:
        min_value = min(formax_min_dataGreatThenZero)
        max_value = max(formax_min_dataGreatThenZero)
        
        id = i+1
        result_data = {
            "id": id,
            "filename": sourceFileRawData_Name,
            "resolution_x": resolution_x,
            "resolution_y": resolution_y,
            "resolution_z": resolution_z,
            "min_value": float(min_value),  # change to float if give non serializable error. 
            "max_value": float(max_value)  #  change to float if give non serializable error
        }

        results.append(result_data)
