''''''

import numpy as np

### MOVE TO GENERATE FIGURES #######################################################
from schemes import FBA, FBC, semi_implicit
from initialiseParams import initialiseParams

#generate params
params_A, params_C = initialiseParams()

#list of indices of the params_A/C to compare
params_indices = [0,1,2]

#list of schemes (callable with inputs u_old, h_old, params) to compare
#(pair them with the right gridtype (A or C))
schemes_with_params = {
    FBA: params_A,
    FBC: params_C,
    semi_implicit: params_C
}

###################################################################################

def compare_schemes_and_params(schemes_with_params, params_indices):

    results = {}

    #loop over schemes
    for scheme, params_list in schemes_with_params.items():

        results[scheme] = {}

        #loop over indices
        for i in params_indices:
            params = params_list[i]

            #initial conditions
            u = params.u0
            h = params.h0

            # Preallocate arrays
            max_h = np.zeros(params.Nt + 1)
            mass = np.zeros(params.Nt + 1)

            # Record initial values
            max_h[0] = np.max(h)
            mass[0] = np.sum(h) * params.dx

            #propogate through time
            for t in range(params.Nt):
                
                #go one time-step forward
                u, h = scheme(u, h, params)

                max_h[t+1] = np.max(h)
                mass[t+1] = np.sum(h) * params.dx