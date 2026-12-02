'''
StoreVariables.py stores the variables inputted by the user and the derived variables
in a class object. It checks that the inputs are the right data-type.
'''

from dataclasses import dataclass, replace
from math import sqrt
import numpy as np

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
        h_init (callable): function to set the initial condition of h
        u_init (callable): function to set the initial condition of u
        gridType (str): either 'A' or 'C' to indicate whether the grid is staggered or not
        alpha (float or None): optional off-centering paramter for semi-implicit schemes
    Derived parameters:
        dx (float): the distance between gridpoints
        dt (float): the length of each time-step
        delta (float): the ratio of dt to dx
        c (float): the courant number, sqrt(gH)dt/dx
        times (list of floats): the times at which u and h are evaluated, length Nt+1
        xh (list of floats): the spatial points at which h is evaluated, length Nx
        xu (list of floats): the spatial points at which u is evaluated, length Nx
        h0 (list of floats): the initial value of h at each point, length Nx
        u0 (list of floats): the initial value of u at each point, length Nx
        M (array or None): the matrix used to find h for a semi-implicit method, shape Nx by Nx
    Outputs:
        params (object): contains the inputs and derived parameters
    '''

    g: float
    H: float
    endTime: float
    xLim: tuple[float, float]
    Nx: int
    Nt: int
    h_init: object #callable function
    u_init: object #callable function
    gridType: str #either 'A' or 'C'
    alpha: float | None = None

    def __post_init__(self):
        '''Checks the inputs are the right data-type and derives the derived variables'''

        #checks inputs are the right type
        if not isinstance(self.g, float):
                    raise TypeError("g must be a float")
        if not isinstance(self.H, float):
                            raise TypeError("H must be a float")
        if not isinstance(self.endTime, float):
                            raise TypeError("endTime must be a float")
        if not isinstance(self.xLim, tuple):
            raise TypeError("xLim must be a tuple")
        if not isinstance(self.Nx, int):
            raise TypeError("Nx must be an integer")
        if not isinstance(self.Nt, int):
            raise TypeError("Nt must be an integer")
        if not callable(self.h_init):
                    raise TypeError("h_init must be callable")
        if not callable(self.u_init):
            raise TypeError("u_init must be callable")
        if self.gridType not in ('A', 'C'):
            raise ValueError("gridType must be 'A' or 'C'")
        if (self.alpha is not None and not isinstance(self.alpha, (int, float))):
            raise TypeError("alpha must be a float or None")

        #calculates derived variables
        self.dx = (self.xLim[1] - self.xLim[0]) / self.Nx
        self.dt = self.endTime / self.Nt
        self.delta = self.dt / self.dx
        self.c = sqrt(self.g * self.H) * self.delta
        self.times = np.linspace(0, self.endTime, self.Nt + 1)
        self.xh = np.linspace(self.xLim[0], self.xLim[1], self.Nx, endpoint = False)

        #if the grid is staggered, then xu is offset by dx/2
        if self.gridType == 'A':
            self.xu = self.xh
        else: 
            self.xu = self.xh + self.dx / 2 

        self.h0 = [self.h_init(x) for x in self.xh]
        self.u0 = [self.u_init(x) for x in self.xu]

        #calculate matrix M if alpha is given
        if self.alpha is not None:
            main_diag = 1 + 2 * self.alpha**2 * self.c**2
            off_diag = - self.alpha**2 * self.c**2
            self.M = np.zeros((self.Nx, self.Nx))
            np.fill_diagonal(self.M, main_diag)
            np.fill_diagonal(self.M[1:], off_diag)
            np.fill_diagonal(self.M[:, 1:], off_diag)
            #periodic boundaries
            self.M[0,-1] = off_diag
            self.M[-1,0] = off_diag
        else:
            self.M = None

        #print some derived variables 
        print(
        f"dx={self.dx:.4f}, "
        f"dt={self.dt:.4f}, "
        f"c={self.c:.4f}"
        )

def u_init(x):
    return 0.1 * x


def h_init(x):
    return 1.0 + 0.01 * x


params = Params(
    g=9.81,
    H=10.0,
    endTime=1.0,
    xLim=(0.0, 4.0),
    Nx=5,
    Nt=4,
    u_init=u_init,
    h_init=h_init,
    gridType="C",
    alpha=0.5,
)