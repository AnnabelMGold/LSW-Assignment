from storeVariables import Params
from dataclasses import replace
from math import sqrt
from helperFunctions import cosBell, alternating, zero

def initialiseParams():
    '''Initialises the parameter sets for the experiments.
    Parameters:
        None
    Returns:
        params_A (list of Params): the parameter sets for the A-grid experiments
        params_C (list of Params): the parameter sets for the C-grid experiments
        both indexed as: 0 = Large c, 1 = Moderate c, 2 = Small c, 3 = One revolution, 
                    4 = Grid-scale oscillations, 5  = Double resolution 
    '''

    #Set L and create cosBell initial condition
    L = 8000000.0
    bell = cosBell(L)

    #create empty list to store the parameters with A-grids
        # 0 = Large c, 1 = Moderate c, 2 = Small c, 3 = One revolution, 
        # 4 = Grid-scale oscillations, 5  = Double resolution
    params_A = [None] * 6
    params_C = [None] * 6

    #Richardson's experiment parameters, and alpha = 1/2
    params_A[0] = Params(g = 10.0, 
                        H = 10000.0, 
                        endTime = 108000.0, 
                        xLim = (0.0, L), 
                        Nx = 40,
                        Nt = 5,
                        h_init = bell,
                        u_init = zero,
                        gridType = "A",
                        alpha = 0.5)
    #Moderate c
    params_A[1] = replace(params_A[0], Nt = 108)
    #Small c
    params_A[2] = replace(params_A[0], Nt = 216)
    #One revolution
    params_A[3] = replace(params_A[0], Nt = 80, endTime = 8000*sqrt(10.0))
    #Grid-scale oscillations
    params_A[4] = replace(params_A[3], h_init = alternating)
    #Double resolution
    params_A[5] = replace(params_A[3], Nx = 80, Nt = 160)

    #create the C-grid parameters
    for j, params in enumerate(params_A):
        params_C[j] = replace(params, gridType = "C")

    return params_A, params_C