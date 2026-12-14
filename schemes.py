'''
Functions implementing one time-step of the FBA, FBC and semi-implicit
numerical schemes for the linear shallow water equations.

Also includes a function for calculating the auxiliary arrays required
by the semi-implicit scheme.
'''

import numpy as np
from helperFunctions import (update_array, forward_difference, 
                             backward_difference, centred_difference)

def FBA(u_old, h_old, params):
    '''
    Advance the velocity and height arrays by one time-step using the
    forward-backward A-grid (FBA) scheme.

    Parameters:
        u_old (1darray):
            Velocity at the current time-step, evaluated at the velocity
            grid points xu.
        h_old (1darray):
            Height deviation at the current time-step, evaluated at the
            height grid points xh.
        params (Params):
            Parameter object containing the physical parameters and
            derived discretisation variables.

    Returns:
        u_new (1darray):
            Velocity at the next time-step.
        h_new (1darray):
            Height deviation at the next time-step.

    Scheme:
        h_new[j] = h_old[j] - (H * delta_ratio / 2)
                   * (u_old[j+1] - u_old[j-1])

        u_new[j] = u_old[j] - (g * delta_ratio / 2)
                   * (h_new[j+1] - h_new[j-1])

    Periodic boundary conditions are applied through the centred
    difference operator.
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
    Advance the velocity and height arrays by one time-step using the
    forward-backward C-grid (FBC) scheme.

    Parameters:
        u_old (1darray):
            Velocity at the current time-step, evaluated at the staggered
            velocity grid points xu.
        h_old (1darray):
            Height deviation at the current time-step, evaluated at the
            height grid points xh.
        params (Params):
            Parameter object containing the physical parameters and
            derived discretisation variables.

    Returns:
        u_new (1darray):
            Velocity at the next time-step.
        h_new (1darray):
            Height deviation at the next time-step.

    Scheme:
        h_new[j] = h_old[j] - H * delta_ratio
                   * (u_old[j] - u_old[j-1])

        u_new[j] = u_old[j] - g * delta_ratio
                   * (h_new[j+1] - h_new[j])

    Periodic boundary conditions are applied through the backward
    and forward difference operators.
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
    Calculate the auxiliary velocity and height arrays required by the
    semi-implicit scheme.

    These arrays contain contributions from the previous time-step
    and are used to form the linear system for the new height values.

    Parameters:
        u_old (1darray):
            Velocity at the current time-step.
        h_old (1darray):
            Height deviation at the current time-step.
        params (Params):
            Parameter object containing the physical parameters,
            discretisation variables and semi-implicit off-centring
            parameter alpha.

    Returns:
        u_prime (1darray):
            Auxiliary velocity array.
        h_prime (1darray):
            Auxiliary height array.

    Auxiliary equations:
        u_prime[j] = u_old[j] - g * (1-alpha) * delta_ratio
                     * (h_old[j+1] - h_old[j])

        h_prime[j] = h_old[j]
                     - H * (1-alpha) * delta_ratio
                     * (u_old[j] - u_old[j-1])
                     - alpha * H * delta_ratio
                     * (u_prime[j] - u_prime[j-1])

    Periodic boundary conditions are applied through the difference
    operators.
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
    Advance the velocity and height arrays by one time-step using the
    semi-implicit scheme.

    The scheme calculates auxiliary arrays, solves a linear system
    for the new height values, and then uses these values to calculate
    the new velocity.

    Parameters:
        u_old (1darray):
            Velocity at the current time-step.
        h_old (1darray):
            Height deviation at the current time-step.
        params (Params):
            Parameter object containing the physical parameters,
            discretisation variables, off-centring parameter alpha
            and matrix M.

    Returns:
        u_new (1darray):
            Velocity at the next time-step.
        h_new (1darray):
            Height deviation at the next time-step.

    Scheme:
        First, calculate the auxiliary arrays u_prime and h_prime.

        Then solve the linear system:

        M h_new = h_prime

        where M represents the periodic matrix corresponding to

        h_new[j] - alpha^2 * c^2
        * (h_new[j+1] - 2*h_new[j] + h_new[j-1]) = h_prime[j].

        Finally, calculate the new velocity:

        u_new[j] = u_prime[j] - alpha * g * delta_ratio
                   * (h_new[j+1] - h_new[j]).

    Periodic boundary conditions are applied throughout.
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