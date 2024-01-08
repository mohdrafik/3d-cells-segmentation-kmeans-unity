import numpy as np
import json
import time
import os

def do_process(filename):
        mat1 = [[1,2,3],[4,5,6],[7,8,9]]  # but in real this will be the 201x201x201 --> (tomri/Tom_RI) matrix of three dimenstion.
        data1 = np.array(mat1,dtype=float)
        # ---> set the threshold which we are getting from the the k-means - clustering and get the hidden layer of the data i.e some part of the yeast cell.
        # here for example arbitary threshold is = 0.5 and lowth,upth is taken from the kmeans clustering.
        # THRESHOLD :  mat1[~((mat1>lowth) & (mat1<=upth))] = 0
        data1[~((data1>3)&(data1<=5))] = 0 # HERE except >3 and <=5 (3,5] value in this given range are left as it is and other values made zero. 
        print("data is thresholded and it is numpy array format.\n")
        print(data1)

        data_list = data1.tolist() 
        # print(data_list)
        # filename = f'data_{time.time()}.json'
        data_path = "E:\\project_flask_unity_test\\processed_datafile"
        complete_path = os.path.join(data_path,filename)
        with open(complete_path,'w') as json_file1:
            # files will be created at the given loaction.
            json.dump(data_list, json_file1) 
            print("data processed and written in the file.\n")

        with open(complete_path, 'r') as json_file:
            loaded_data = json.load(json_file)
        print("\nLoaded NumPy Array:")
        print(loaded_data)

        data_array = np.array(loaded_data)
        print("data back to numpy array:\n",data_array)

        return "data processed and written in the file.\n"

if __name__== "__main__":
     filename = f'data_{time.time()}.json'
     do_process(filename)
