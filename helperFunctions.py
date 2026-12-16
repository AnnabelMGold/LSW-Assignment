'''
Helper functions for the linear shallow water (LSW) code.

Includes functions to:
    - Calculate the relative L2 error between numerical and analytical solutions.
    - Create initial conditions (cosine bell, alternating and zero).
    - Calculate forward, backward and centred differences of arrays.
    - Update an array by a scaled increment.
    - Calculate the analytical solution when the initial velocity is zero.
    - Calculate variations in mass over the course of a simulation.
    - Print mass variations for different numerical schemes and parameter sets.
    - Evaluate the dispersion relation equation for FBA, FBC and CN.
'''

import numpy as np

def l2error(numerical, analytic):
    '''
    Calculate the relative L2 error between numerical and analytical solutions.

    Parameters:
        numerical (1darray):
            Numerical solution.
        analytic (1darray):
            Analytical solution.

    Returns:
        l2 (float):
            Relative L2 error, calculated as the L2 norm of the difference
            divided by the L2 norm of the analytical solution.
    '''
    return np.sqrt(np.sum((numerical - analytic)**2)/np.sum((analytic**2)))

def cosBell(L):
    '''
    Create a cosine bell initial condition over the interval [L/3, 2L/3].

    The function is zero outside this interval and reaches a maximum value
    of one at its midpoint.

    Parameters:
        L (float):
            Length of the periodic domain.

    Returns:
        bell (callable):
            Function accepting an array of spatial points and returning
            the corresponding cosine bell values.
    '''

    def bell(x):
        return np.where((x >= L/3) & (x <= 2*L/3), 0.5 * (1 - np.cos(6*np.pi*(x - L/3)/L)), 0.0)

    return bell

def alternating(x):
    '''
    Generate an alternating sequence of 1 and -1 over the spatial grid.

    Parameters:
        x (1darray):
            Spatial points at which the initial condition is evaluated.

    Returns:
        array (1darray):
            Array of alternating values 1 and -1, with the same length as x.
    '''
    return (-1.0)**np.arange(len(x))

def zero(x):
    '''
    Generate an initial condition of zero at every spatial grid point.

    Parameters:
        x (1darray):
            Spatial points at which the initial condition is evaluated.

    Returns:
        array (1darray):
            Array of zeros with the same shape as x.
    '''
    return np.zeros_like(x)

def update_array(original_array, delta_ratio, extra_scale_factor, increment_array):
    '''
    Update an array by subtracting a scaled increment.

    Parameters:
        original_array (1darray):
            Array to be updated.
        delta_ratio (float):
            Ratio of the time-step to the spatial grid spacing, dt/dx.
        extra_scale_factor (float):
            Additional scaling factor applied to the increment.
        increment_array (1darray):
            Array containing the increments before scaling.

    Returns:
        array (1darray):
            Updated array, calculated as

            original_array - extra_scale_factor * delta_ratio * increment_array.
    '''
    return original_array - extra_scale_factor * delta_ratio * increment_array

def forward_difference(array):
    '''
    Calculate the forward difference of an array using periodic boundaries.

    Parameters:
        array (1darray):
            Array to be differenced.

    Returns:
        difference (1darray):
            Forward difference, where

            difference[i] = array[i+1] - array[i],

            with periodic wrapping at the boundary.
    '''
    return np.roll(array, -1) - array

def backward_difference(array):
    '''
    Calculate the backward difference of an array using periodic boundaries.

    Parameters:
        array (1darray):
            Array to be differenced.

    Returns:
        difference (1darray):
            Backward difference, where

            difference[i] = array[i] - array[i-1],

            with periodic wrapping at the boundary.
    '''
    return array - np.roll(array, 1)

def centred_difference(array):
    '''
    Calculate the centred difference of an array using periodic boundaries.

    Parameters:
        array (1darray):
            Array to be differenced.

    Returns:
        difference (1darray):
            Centred difference, where

            difference[i] = array[i+1] - array[i-1],

            with periodic wrapping at the boundary.
    '''
    return np.roll(array, -1) - np.roll(array, 1)


def analytical_solution(t, params):
    '''
    Calculate the analytical velocity and height solutions for the linear
    shallow water equations, assuming zero initial velocity and a
    periodic domain.

    The solution is obtained by combining two travelling waves moving
    in opposite directions, each evaluated using the initial height
    condition at a shifted spatial position.

    Parameters:
        t (float):
            Time at which to evaluate the analytical solution.
        params (Params):
            Parameter object containing the simulation parameters,
            initial conditions and derived variables.

    Returns:
        u (1darray):
            Analytical velocity evaluated at the velocity grid points xu.
        h (1darray):
            Analytical height deviation evaluated at the height grid
            points xh.
    '''

    # Check that the initial velocity is zero
    if np.any(params.u0 != 0):
        raise ValueError(
            "Analytical solution requires zero initial velocity."
        )

    # Extract parameters
    L = params.xLim[1] - params.xLim[0]
    wave_speed = params.wave_speed
    xh = params.xh
    xu = params.xu
    h_init = params.h_init
    H = params.H

    # Calculate the height solution at xh using two travelling waves
    # travelling in opposite directions
    xh_left = (xh - wave_speed*t) % L
    xh_right = (xh + wave_speed*t) % L

    # Evaluate the initial height function at the shifted positions
    h_left = h_init(xh_left)
    h_right = h_init(xh_right)

    # Combine the two travelling waves to obtain the height solution
    h = 0.5 * (h_left + h_right)

    # Calculate the velocity solution at xu
    # The velocity is proportional to the difference between the two
    # travelling waves
    xu_left = (xu - wave_speed*t) % L
    xu_right = (xu + wave_speed*t) % L

    # Evaluate the initial height function at the shifted velocity positions
    u_left = h_init(xu_left)
    u_right = h_init(xu_right)

    # Calculate the velocity solution
    u = wave_speed / (2 * H) * (u_left - u_right)

    return u, h

def mass_variation(mass):
    '''
    Calculate the maximum absolute deviation of mass from its initial value.

    Parameters:
        mass (1darray):
            Array containing the mass at each time-step.

    Returns:
        variation (float):
            Maximum absolute difference between the mass at any time-step
            and its initial value.
    '''

    variation = np.max(np.abs(mass - mass[0]))

    return variation

def print_mass_variations(results):
    '''
    Calculate and print the maximum mass deviation for each numerical
    scheme and parameter set.

    Parameters:
        results (dict):
            Nested dictionary containing simulation results, indexed by
            numerical scheme and parameter set. Each entry must contain
            a 'mass' array.

    Returns:
        None.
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

import numpy as np


def dispersion_FBA(x, c):
    """
    Calculate the dimensionless numerical dispersion relation
    for the Forward-Backward scheme on an A-grid.

    Parameters
    ----------
    x : float or numpy.ndarray
        Dimensionless wavenumber, k * dx.
    c : float
        Courant number, sqrt(gH) * dt / dx.

    Returns
    -------
    float or numpy.ndarray
        Dimensionless frequency, omega * dt / c.
    """
    return 2 * np.arcsin(c * np.sin(x) / 2) / c


def dispersion_FBC(x, c):
    """
    Calculate the dimensionless numerical dispersion relation
    for the Forward-Backward scheme on a C-grid.

    Parameters
    ----------
    x : float or numpy.ndarray
        Dimensionless wavenumber, k * dx.
    c : float
        Courant number, sqrt(gH) * dt / dx.

    Returns
    -------
    float or numpy.ndarray
        Dimensionless frequency, omega * dt / c.
    """
    return 2 * np.arcsin(c * np.sin(x / 2)) / c


def dispersion_CN(x, c):
    """
    Calculate the dimensionless numerical dispersion relation
    for the Crank-Nicolson scheme on a C-grid.

    Parameters
    ----------
    x : float or numpy.ndarray
        Dimensionless wavenumber, k * dx.
    c : float
        Courant number, sqrt(gH) * dt / dx.

    Returns
    -------
    float or numpy.ndarray
        Dimensionless frequency, omega * dt / c.
    """
    return 2 * np.arctan(c * np.sin(x / 2)) / c