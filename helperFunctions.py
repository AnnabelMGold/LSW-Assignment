'''Helper functions for the LSW code. Includes functions to:
        calculate the l2 error norm,
        create initial conditions (cosine bell, alternating, zero),
        calculate the differences between two arrays (centred, forward and backward),
        increment an array by a certain scaled value,
        calculate the analytical solution in the case that u_init = zero
        calculate the variation from the initial mass.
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


def analytical_solution(t, params):
    '''
    Calculate the analytical velocity and height solutions at time t for the
    linear shallow water equations, assuming zero initial velocity and a
    periodic domain.

    Parameters:
        t (float):
            Time at which to evaluate the analytical solution.
        params (object):
            Parameter object containing the simulation parameters and derived
            variables, including:
                g (float): Gravitational acceleration.
                H (float): Mean fluid depth.
                Nx (int): Number of spatial grid points.
                dx (float): Spatial grid spacing.
                xh (array): Spatial locations of the height values.
                xu (array): Spatial locations of the velocity values.
                h_init (callable): Function defining the initial height deviation.
                u0 (array): Initial velocity values.

    Returns:
        u (array):
            Analytical velocity evaluated at the points in xu.
        h (array):
            Analytical height deviation evaluated at the points in xh.
    '''

    # Check that the initial velocity is zero
    if np.any(params.u0 != 0):
        raise ValueError(
            "Analytical solution requires zero initial velocity."
        )

    # Calculate the domain length and wave speed
    L = params.Nx * params.dx
    wave_speed = np.sqrt(params.g * params.H)

    # Calculate the height solution at xh using two travelling waves
    # travelling in opposite directions
    xh_left = (params.xh - wave_speed*t) % L
    xh_right = (params.xh + wave_speed*t) % L

    # Evaluate the initial height function at the shifted positions
    h_left = params.h_init(xh_left)
    h_right = params.h_init(xh_right)

    # Combine the two travelling waves to obtain the height solution
    h = 0.5 * (h_left + h_right)

    # Calculate the velocity solution at xu
    # The velocity is proportional to the difference between the two
    # travelling waves
    xu_left = (params.xu - wave_speed*t) % L
    xu_right = (params.xu + wave_speed*t) % L

    # Evaluate the initial height function at the shifted velocity positions
    u_left = params.h_init(xu_left)
    u_right = params.h_init(xu_right)

    # Calculate the velocity solution
    u = wave_speed / (2 * params.H) * (u_left - u_right)

    return u, h

def mass_variation(mass):
    '''
    Calculate the maximum absolute deviation of mass from its initial value.

    Parameters:
        mass (array):
            Array containing the mass at each time-step.

    Returns:
        variation (float):
            Maximum absolute deviation of mass from its initial value.
    '''

    variation = np.max(np.abs(mass - mass[0]))

    return variation

def print_mass_variations(results):
    '''
    Calculate and print the maximum mass deviation for each numerical scheme
    and parameter set.

    Parameters:
        results (dict):
            Nested dictionary containing the simulation results generated
            by mass_max_final_vals.

    Returns:
        None: Prints the mass variation for each scheme and parameter set.
    '''

    # Loop over numerical schemes
    for scheme, params_results in results.items():

        # Loop over parameter sets
        for i, result in params_results.items():

            # Calculate maximum mass deviation
            variation = mass_variation(result['mass'])

            # Print results
            print(f'{scheme.__name__ if callable(scheme) else scheme}, '
                  f'params {i}: {variation:.6e}')