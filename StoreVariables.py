'''
StoreVariables.py stores the variables inputted by the user and the derived variables
in a class object. It checks that the inputs are the right data-type.
'''

from dataclasses import dataclass, replace

@dataclass
class Params:
    '''
    Stores the variables inputted by the user and the derived variables
    in a class object. It checks that the inputs are the right data-type.
    Inputs:
        g (float): gravitational field strength
        H (float): mean fluid depth
        endTime (float): the time the simulation is run up to (inclusive)
        xLim (tuple): the minimum (xLim[0]) and maximim (xLim[1]) x-values of the domain
        Nx (int): the number of points in space
        Nt (int): the number of time-steps
        u_init (callable): function to set the initial condition of u
        h_init (callable): function to set the initial condition of h
        gridType (str): either 'A' or 'C' to indicate whether the grid is staggered or not
        alpha (float or None): optional off-centering paramter for semi-implicit schemes
    Derived parameters:
        dx (float): the distance between gridpoints
        dt (float): the length of each time-step
        delta (float): the ratio of dt to dx
        c (float): the courant number, sqrt(gH)dt/dx
        times (list of floats): the times at which u and h are evaluated, length nt+1
        xh (list of floats): the spatial points at which h is evaluated, length nx
        xu (list of floats): the spatial points at which u is evaluated, length nx
        u0 (list of floats): the initial value of u at each point, length nx
        h0 (list of floats): the initial value of h at each point, length nx
        M (array or None): the matrix used to find h for a semi-implicit method
    Outputs:
        params (object): contains the inputs and derived parameters
    '''

    g: float
    H: float
    endTime: float
    xLim: tuple[float, float]
    Nx: int
    Nt: int
    u_init: object #callable function
    h_init: object #callable function
    gridType: str #either 'A' or 'C'
    alpha: float | None = None