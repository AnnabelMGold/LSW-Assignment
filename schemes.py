'''A function that calculates the auxiliary arrays required for the semi-implicit scheme 
    and functions that implement one time step of the
    FBA scheme, FBC scheme, and the semi-implicit scheme. 
'''

import numpy as np
from helperFunctions import (update_array, forward_difference, 
                             backward_difference, centred_difference)

def FBA(u_old, h_old, params):
    '''
    Uses the FBA scheme to move u_old and h_old one time step forward in time
    Inputs:
        u_old (array): the vector of velocities with u[j] corresponding to u(x_{j+1/2})
        h_old (array): the vector of height deviations
        params (object): contains the simulation parameters and derived parameters
    Returns:
        u_new (array): the vector of velocities at the next time-step 
                        with u[j] corresponding to u(x_{j+1/2})
        h_new (array): the vector of height deviations at the next time-step
    Equations:
        h_new[j] = h_old[j] - (H * delta_ratio / 2) * (u_old[j+1] - u_old[j-1])
        u_new[j] = u_old[j] - (g * delta_ratio / 2) * (h_new[j+1] - h_new[j-1])
    '''

    #extract parameters
    delta_ratio = params.delta_ratio
    g = params.g
    H = params.H

    #one time-step forward
    h_new = update_array(h_old, delta_ratio, H/2, centred_difference(u_old))
    u_new = update_array(u_old, delta_ratio, g/2, centred_difference(h_new))

    return u_new, h_new  

def FBC(u_old, h_old, params):
    '''
    Uses the FBC scheme to move u_old and h_old one time step forward in time
        Inputs:
            u_old (array): the vector of velocities with u[j] corresponding to u(x_{j+1/2})
            h_old (array): the vector of height deviations
            params (object): contains the simulation parameters and derived parameters
        Returns:
            u_new (array): the vector of velocities at the next time-step 
                            with u[j] corresponding to u(x_{j+1/2})
            h_new (array): the vector of height deviations at the next time-step
        Equations:
            h_new[j] = h_old[j] - (H * delta_ratio) * (u_old[j] - u_old[j-1])
            u_new[j] = u_old[j] - (g * delta_ratio) * (h_new[j+1] - h_new[j])
        '''

    #extract parameters
    delta_ratio = params.delta_ratio
    g = params.g
    H = params.H

    #one time-step forward
    h_new = update_array(h_old, delta_ratio, H, backward_difference(u_old))
    u_new = update_array(u_old, delta_ratio, g, forward_difference(h_new))

    return u_new, h_new

def auxilliary(u_old, h_old, params):
    '''
    Calculates the auxiliary arrays made up of values known at that time-step
    required for the semi-implicit scheme.
    Inputs:
        u_old (array): the vector of velocities with u[j] corresponding to u(x_{j+1/2})
        h_old (array): the vector of height deviations
        params (object): contains the simulation parameters and derived parameters
    Returns:
        u_prime (array): the auxiliary vector u_prime with u[j] corresponding to u(x_{j+1/2})
        h_prime (array): the auxiliary vector h_prime
    Equations:
        u_prime[j] = u_old[j] - g * (1 - alpha) * delta_ratio * (h_old[j+1] - h_old[j])
        h_prime[j] = h_old[j] - H * (1 - alpha) * delta_ratio * (u_old[j] - u_old[j-1]) 
                        - alpha * H * delta_ratio * (u_prime[j] - u_prime[j-1])
    '''

    #extract parameters
    delta_ratio = params.delta_ratio
    g = params.g
    H = params.H
    alpha = params.alpha

    #calculate auxiliaries
    u_prime = update_array(u_old, delta_ratio, g*(1-alpha), forward_difference(h_old))
    h_temp = update_array(h_old, delta_ratio, H*(1-alpha), backward_difference(u_old))
    h_prime = update_array(h_temp, delta_ratio, alpha*H, backward_difference(u_prime))

    return u_prime, h_prime

def semi_implicit(u_old, h_old, params):
    '''
    Uses the semi-implicit scheme to move u_old and h_old one time step forward in time
    Inputs:
        u_old (array): the vector of velocities with u[j] corresponding to u(x_{j+1/2})
        h_old (array): the vector of height deviations
        params (object): contains the simulation parameters and derived parameters
    Returns:
        u_new (array): the vector of velocities at the next time-step 
                        with u[j] corresponding to u(x_{j+1/2})
        h_new (array): the vector of height deviations at the next time-step
    Equations:
        h_new[j] - c^2 alpha^2 (h_new[j+1] - 2h_new[j] + h_new[j-1]) = h_prime[j]
        i.e. M (h_new) = h_prime
        u_new[j] = u_prime[j] - alpha * g * delta_ratio * (h_new[j+1] - h_new[j])
    '''

    #extract parameters
    M = params.M
    delta_ratio = params.delta_ratio
    g = params.g
    alpha = params.alpha

    #calculate auxiliary parameters
    u_prime, h_prime = auxilliary(u_old, h_old, params)

    #solve matrix equation
    h_new = np.linalg.solve(M, h_prime)

    #back-substitution
    u_new = update_array(u_prime, delta_ratio, alpha * g, forward_difference(h_new))

    return u_new, h_new