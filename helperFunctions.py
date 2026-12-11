'''Helper functions for the LSW code. Includes functions to:
        calculate the l2 error norm,
        to create initial conditions (cosine bell, alternating, zero),
        calculate the differences between two arrays (centred, forward and backward),
        to increment an array by a certain scaled value,
        and to calculate the analytical solution in the case that u_init = zero.
    '''

import numpy as np

def l2error(numerical, analytic):
    '''
    Returns the l2 error norm of the numerical solution in comparison to the analytic solution.
    Parameters:
        numerical (1darray): The numerical solution
        analytic (1darray): The analytic solution
    Returns
        l2 (float): The l2 error norm
    '''
    return np.sqrt(np.sum((numerical - analytic)**2)/np.sum((analytic**2)))

def cosBell(L):
    '''
    Returns a callable function that creates a cosine bell shape between
    L/3 and 2L/3, and is zero elsewhere.
    Parameters:
        L (float): The length of the domain
    Returns:
        bell (callable): A function that takes a np.array of x values
                         and returns the cosine bell values at those points.
    '''

    def bell(x):
        return np.where((x >= L/3) & (x <= 2*L/3), 0.5 * (1 - np.cos(6*np.pi*(x - L/3)/L)), 0.0)

    return bell

def alternating(x):
    '''
    A callable function that returns alternating values of 1 and -1 for each grid point.
    Parameters:
        x (np.array): The spatial points
    Returns:
        np.array: An array the same length as x with alternating values of 1 and -1.
    '''
    return (-1.0)**np.arange(len(x))

def zero(x):
    '''
    A callable function that returns zeros for each grid point.
    Parameters:
        x (np.array): The spatial points
    Returns:
        np.array: An array the same length as x with all values being 0.
    '''
    return np.zeros_like(x)

def update_array(original_array, delta_ratio, extra_scale_factor, increment_array):
    '''
    Updates an array by subtracting a scaled value.
    Parameters:
        original_array (np.array): The array to be updated
        delta_ratio (float): the ratio of dt to dx
        extra_scale_factor (float): The factor by which to scale the increment value
        increment_array (np.array): The values by which to update the array 
                                    (without the scale factor)
    Returns:
        np.array: The updated array: 
                original_array - extra_scale_factor * delta_ratio * increment_array
    '''
    return original_array - extra_scale_factor * delta_ratio * increment_array

def forward_difference(array):
    '''
    Calculates the forward difference of an array (periodic).
    Parameters:
        array (np.array): The array to be differenced
    Returns:
        np.array: The forward difference of the array:
                forward_difference[i] = array[i+1] - array[i]
    '''
    return np.roll(array, -1) - array

def backward_difference(array):
    '''
    Calculates the backward difference of an array (periodic).
    Parameters:
        array (np.array): The array to be differenced
    Returns:
        np.array: The backward difference of the array:
                backward_difference[i] = array[i] - array[i-1]
    '''
    return array - np.roll(array, 1)

def centred_difference(array):
    '''Calculates the centred difference of an array (periodic).
    Parameters:
        array (np.array): The array to be differenced
    Returns:
        np.array: The centred difference of the array:
            centred_difference[i] = array[i+1] - array[i-1]'''
    return np.roll(array, -1) - np.roll(array, 1)

def analytical_h(t, params):
    '''
    Calculate the analytical height solution of the linear shallow water
    equations at time t, given an initial velocity of zero.
    Parameters:
        t (float) : Time at which to evaluate the analytical solution.
        params : Parameter object containing the spatial grid xh, domain length,
            gravitational acceleration, mean fluid depth and initial height
            function h_init.
    Returns:
        h (array) : Analytical height deviation at time t.
    '''

    if params.u_init is not zero:
        raise ValueError("Analytical solution requires u_init to be the zero function.")

    x = params.xh
    L = params.Nx * params.dx
    wave_speed = np.sqrt(params.g * params.H)

    # Positions of the two travelling waves
    x_left = (x - wave_speed*t) % L
    x_right = (x + wave_speed*t) % L

    # Evaluate initial height at shifted positions
    h_left = params.h_init(x_left)
    h_right = params.h_init(x_right)

    # Calculate analytical height
    h = 0.5 * (h_left + h_right)

    return h