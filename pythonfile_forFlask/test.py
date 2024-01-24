# from interactive_plot3d import plot3d_yeastSegmentdata
# import matplotlib.pyplot as plt
import numpy as np 
import json
import time
import os
# print("original data x:\n",x)
# for i in range(3):
#     seg = x
#     xdata = x.copy()
#     xdata= xdata.flatten()
#     xaxis= list(range(np.size(x)))
#     print("\t ------- loop no -----:",i)
#     aux=np.zeros_like(x)
#     print("before seg cpmo with i \n ",aux)
#     aux[seg==i] =1
#     print("after the comp with seg \n",aux)
#     segdata = aux*x
#     print("after all procees final seg data \n",segdata)
#     print("\t ------- END END OF loop no -----: \t",i)
# plot3d_yeastSegmentdata(xaxis,xdata)
filename = 'pdata'

def dataprocesnsave(filename):
    for i in range(4):
        print(" i am in loop:\t",i)
        timestamp = time.time()
        filename = f'{filename}{str(timestamp).replace(".", "").replace(":", "")}.json'
        # filename = f'filename_{i}.json'

        x = np.random.randint(1,9,size=(1,4))
        data = x
        data2save = data.tolist()
            # data_path = "E:\\project_flask_unity_test\\processed_datafile"
        data_path = "E:\\project_flask_unity_test\\pythonfile_forFlask"
        complete_path = os.path.join(data_path,filename)
        with open(complete_path,'w') as json_file1:
            # files will be created at the given loaction.
            json.dump(data2save, json_file1) 
            print("data processed and written in the file.\n",filename)
        filename='pdata'    

if __name__ =="__main__":
    dataprocesnsave(filename)