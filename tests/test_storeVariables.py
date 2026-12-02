import numpy as np
from storeVariables import Params

def u_init(x):
    return 0.0

def h_init(x):
    return 1.0


params = Params(
    g=9.81,
    H=10.0,
    endTime=100.0,
    xLim=(0.0, 1000.0),
    Nx=100,
    Nt=1000,
    u_init=u_init,
    h_init=h_init,
    gridType="C",
    alpha=0.5,
)

print(params.__dict__)