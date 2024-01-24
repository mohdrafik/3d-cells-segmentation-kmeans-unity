# plot data which are extracted from the process.py file.

import numpy as np
# import matplotlib.pyplot as plt  # enable when need to save the 3d plots
import plotly.graph_objects as go
# import plotly.io as pio  # enable when need to save the 3d plots

def plot3d_yeastSegmentdata(data,saved_plt_filename):
    
    array_3d = data  #  have 3D numpy array with shape (201, 201, 201)
    # Create a 3D meshgrid
    x, y, z = np.meshgrid(np.arange(201), np.arange(201), np.arange(201))
    # Get the values and coordinates for the points with values greater than 0
    x_vals = x[array_3d > 0].flatten()
    y_vals = y[array_3d > 0].flatten()
    z_vals = z[array_3d > 0].flatten()
    values = array_3d[array_3d > 0].flatten()
#     custom_colormap = np.where(array_3d > 0, 'red', 'blue')
    # Create a 3D scatter plot
    fig = go.Figure(data=go.Scatter3d(
        x=x_vals,
        y=y_vals,
        z=z_vals,
        mode='markers',
        marker=dict(
            size=1,
            color=values,
            colorscale='Viridis',
            opacity=0.5

        )
    ))

    # Set labels for each axis
    fig.update_layout(scene=dict(
    xaxis_title=' ',
    yaxis_title=' ',
    zaxis_title=' ',
    xaxis=dict(
        showgrid=False,
        zeroline=False,
        showline=False,
        showticklabels=False,
    ),
    yaxis=dict(
        showgrid=False,
        zeroline=False,
        showline=False,
        showticklabels=False,
    ),
    zaxis=dict(
        showgrid=False,
        zeroline=False,
        showline=False,
        showticklabels=False,
    ),
    aspectmode = 'auto',    
    ))
    fig.update_layout(margin=dict(l=0, r=0, b=0, t=0))
#     fig.update_layout(scene=dict(bgcolor='white'))
    fig.update_layout(scene=dict(bgcolor='rgba(255,255,255,0)'))

    # Set isometric view
    fig.update_layout(scene_camera=dict(
    center=dict(x=0, y=0, z=0),
    eye=dict(x=1.5, y=1.5, z=1.5)
    ))
# # these lines for the plot saving and filename as given in the argument of the plot function. want 
# #  want to see the plot then uncomment the back
# #     filename1 = plot_savefilename+'.png'
# #     print(filename1)
# # #   plt.tight_layout()
# #     pio.write_image(fig,filename1,format='png', width=600, height=400,scale=5)
# # #     plt.savefig(filename1, dpi=400, bbox_inches='tight')
# #     # Show the interactive plot

    fig.show()

      

if __name__=="__main__":
    plot3d_yeastSegmentdata()


 # <------------------ this is to understand the np.meshgrid() --------------> 
# import numpy as np
# # x=range(2)
# # y= range(2)
# x,y =np.meshgrid(np.arange(3),np.arange(2))
# print(x)
# print(y)
# x1 = [[1,2,4],[9,8,7]]
# x1=np.array(x1)
# print(x1)
# print(x1.flatten()) 
# the output of these lines: -------------------------><------------->
#
# [[0 1 2]
#  [0 1 2]]
# [[0 0 0]
#  [1 1 1]]
# [[1 2 4]
#  [9 8 7]]
# [1 2 4 9 8 7]   <------------ x1.flatten() result


