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