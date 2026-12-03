import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import ListedColormap
from mpl_toolkits.mplot3d import Axes3D


def plotonion(data, nsize, count, sep_figure_window,ax):
    print("------- I am plotting wait-------- an d upsize=\t", nsize)
    x, y, z = np.meshgrid(np.arange(nsize), np.arange(nsize), np.arange(nsize))
    x = x.flatten()
    y = y.flatten()
    z = z.flatten()
    data = data.flatten()

    # Create a colormap with white for zero values and a gradient for non-zero values
    colors = np.zeros((len(data), 4))
    # if count%2 == 0:
    # colors[data != 0, :] = cm.viridis(data[data != 0])   
    # colors[data != 0, :] = cm.cividis(data[data != 0])   
    colors[data != 0, :] = cm.plasma(data[data != 0])   
    # colors[data != 0, :] = cm.magma(data[data != 0])   
    # colors[data != 0, :] = cm.inferno(data[data != 0])   
    # colors[data != 0, :] = cm.rainbow(data[data != 0])   
    # colors[data != 0, :] = cm.jet(data[data != 0])   
    # alphavalue = count*0.01
    alphavalue = None
    # cz = np.linspace(0,1,nsize**3) 
    if sep_figure_window == 1:
        # Create a figure and 3D axis
        print(" enteered ----------------- in function if statement------------- ")
        # fig = plt.figure()
        # ax = fig.add_subplot(111, projection='3d')
        
        # Scatter plot with the specified colors
        ax.scatter(x, y, z, c=colors, s=1,alpha=alphavalue)
        # ax.scatter(x, y, z,30+count, c=cz, s=1,alpha=alphavalue)
        ax.set_facecolor('lightgrey')

        # Set labels and show the plot
        ax.set_xlabel('X Label')
        ax.set_ylabel('Y Label')
        ax.set_zlabel('Z Label')
       
        # plt.show()
       
    else:
       
            # If ax is not provided, create a new subplot
        if ax is None:
            print("check each time enter in this or not count::\t",count)
            fig = plt.figure()
            ax = fig.add_subplot(111, projection='3d')

        # Scatter plot with the specified colors
        ax.scatter(x, y, z, c=colors, s=1,alpha = alphavalue)
        # ax.scatter(x, y, z, c=cz, s=1,alpha =alphavalue)
        ax.set_facecolor('lightgrey')

        # Set labels
        ax.set_xlabel('X Label')
        ax.set_ylabel('Y Label')
        ax.set_zlabel('Z Label')

    


if __name__=="__main__":
    data = np.random.randint(0,5,size=(60,60,60))
    data[data>2] = 0
    nsize = data.shape[0]
    count = 1
    sep_figure_window = 0
    plotonion(data, nsize,count,sep_figure_window,ax=None)
    # print(data)
    plt.show()