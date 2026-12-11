''''''

import numpy as np

def mass_max_final_vals(schemes_with_params, params_indices):
    '''
    Compare schemes and parameter sets by tracking the mass and maxmium h value over time.
    Records the values of u and h at the end-time too.
    Parameters:
        schemes_with_params (dict) :
            Dictionary pairing each numerical scheme (callable) with its corresponding list 
            of parameter sets (either params_A or params_C generated from initialiseParams).
            Each scheme should take (u_old, h_old, params) as inputs and return (u_new, h_new).
        params_indices (list) : 
            list of indices specifying which members of the parameter set should be used.
    Returns: 
        results (dict) :
            Nested dictionary of the form results[scheme][index][property] with properties 
            'max_h' = the maximum height of fluid deviation above the mean fluid depth,
            'mass' = an approximation of the mass of the fluid deviation = sum(h) * dx,
            'final_u' = the value of the velocity at the end-time,
            'final_h' = the value of the height of the fluid deviation at the end-time.
            These arrays are length Nt + 1, from time t_0 to t_Nt
    '''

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

                #record maximum and mass
                max_h[t+1] = np.max(h)
                mass[t+1] = np.sum(h) * params.dx

            # Store results
            results[scheme][i] = {
                'max_h': max_h,
                'mass': mass,
                'final_u': u,
                'final_h': h 
            }
    return results