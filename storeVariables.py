'''
StoreVariables.py defines the Params dataclass, which stores the input
parameters for a numerical simulation and calculates the corresponding
derived parameters, initial conditions and (where required) matrix M.
Input parameters are checked for valid data types and values.
'''

from dataclasses import dataclass
from math import sqrt
import numpy as np

@dataclass
class Params:
    '''
    Stores the input parameters and derived variables for a numerical
    simulation of the linear shallow water equations.

    Input parameters:
        g (float): gravitational acceleration.
        H (float): mean fluid depth.
        endTime (float): final time of the simulation.
        xLim (tuple): minimum and maximum spatial coordinates of the domain.
        Nx (int): number of spatial grid points.
        Nt (int): number of time steps.
        h_init (callable): function defining the initial height deviation, h.
        u_init (callable): function defining the initial velocity, u.
        gridType (str): grid arrangement, either 'A' or 'C'.
            'A' indicates a collocated grid, while 'C' indicates a staggered grid.
        alpha (float or None): optional off-centering parameter used by
            the semi-implicit scheme.

    Derived parameters:
        dx (float): spatial grid spacing.
        dt (float): time-step length.
        delta_ratio (float): ratio of the time-step length to spatial grid spacing,
            dt/dx.
        wave_speed (float): gravity wave speed, sqrt(gH).
        c (float): Courant number, sqrt(gH)dt/dx.
        times (numpy.ndarray): times at which the solution is evaluated,
            containing Nt + 1 values.
        xh (numpy.ndarray): spatial coordinates at which h is evaluated,
            containing Nx values.
        xu (numpy.ndarray): spatial coordinates at which u is evaluated,
            containing Nx values.
        h0 (numpy.ndarray): initial height deviation at the points in xh.
        u0 (numpy.ndarray): initial velocity at the points in xu.
        M (numpy.ndarray or None): periodic matrix used by the semi-implicit
            scheme, with dimensions Nx by Nx. None if alpha is not specified.

    Returns:
        Params: an instance containing the input parameters and all
            calculated derived parameters.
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
        '''Validate input parameters and calculate the derived variables.'''

        # Check that input parameters have the required data types and values.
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

        # Calculate spatial and temporal grid spacing, wave speed and Courant number.
        self.dx = (self.xLim[1] - self.xLim[0]) / self.Nx
        self.dt = self.endTime / self.Nt
        self.delta_ratio = self.dt / self.dx
        self.wave_speed = sqrt(self.g * self.H)
        self.c = self.wave_speed * self.delta_ratio
        self.times = np.linspace(0, self.endTime, self.Nt + 1)
        self.xh = np.linspace(self.xLim[0], self.xLim[1], self.Nx, endpoint = False)

        # On a C-grid, velocity points are offset from height points by dx/2.
        if self.gridType == 'A':
            self.xu = self.xh
        else: 
            self.xu = self.xh + self.dx / 2 

        self.h0 = self.h_init(self.xh)
        self.u0 = self.u_init(self.xu)

        # Construct the periodic matrix M when an off-centering parameter is specified.
        if self.alpha is not None:
            main_diag = 1 + 2 * self.alpha**2 * self.c**2
            off_diag = - self.alpha**2 * self.c**2
            self.M = np.zeros((self.Nx, self.Nx))
            np.fill_diagonal(self.M, main_diag)
            np.fill_diagonal(self.M[1:], off_diag)
            np.fill_diagonal(self.M[:, 1:], off_diag)
            # Add the corner entries required by the periodic boundary conditions.
            self.M[0,-1] = off_diag
            self.M[-1,0] = off_diag
        else:
            self.M = None