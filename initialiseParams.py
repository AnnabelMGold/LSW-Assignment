from storeVariables import Params
from dataclasses import replace
from math import sqrt

def initialiseParams():
    '''TODO'''

    #Set L and create cosBell initial condition
    L = 8000000.0
    #TODO

    #create empty list to store the parameters with A-grids
    # 0 = Large c, 1 = Moderate c, 2 = Small c, 3 = One revolution, 
    # 4 = Double resolution, 5  = Grid-scale oscillations
    params_A = [None] * 6
    params_C = [None] * 6

    #Richardson's experiment parameters
    params_A[0] = Params(g = 10.0, 
                        H = 10000.0, 
                        endTime = 108000.0, 
                        xLim = (0.0, L), 
                        Nx = 40,
                        Nt = 5,
                        #h_init = TODO
                        #u_init = TODO 
                        gridType = "A")
    #Moderate c
    params_A[1] = replace(params_A[0], Nt = 108)
    #Small c
    params_A[2] = replace(params_A[0], Nt = 216)
    #One revolution
    params_A[3] = replace(params_A[0], Nt = 80, endTime = 8000*sqrt(10.0))
    #Double resolution
    params_A[4] = replace(params_A[3], Nx = 80, Nt = 160)
    #Grid-scale oscillations
    #params_A[5] = replace(params_A[3], h_init = TODO)

    #create the C-grid parameters
    for j, params in enumerate(params_A):
        params_C[j] = replace(params, gridType = "C")

    return params_A, params_C