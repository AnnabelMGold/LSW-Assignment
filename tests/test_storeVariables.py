'''Checks that storeVariables.py stores the inputs and derived variables correctly 
for an A-grid and a C-grid. Checks that 'replace' works as expected.'''

import numpy as np
import pytest
from storeVariables import Params
from dataclasses import replace

#set up initial conditions for testing
def u_init(x):
    return 0.1 * x
def h_init(x):
    return 1.0 + 0.01 * x

def test_params():
    '''Checks that storeVariables.py stores the inputs and derived variables correctly 
        for an A-grid and a C-grid. Checks that 'replace' works as expected.'''

    #create A-grid and C-grid parameter sets
    params_A = Params(
        g=9.8,
        H=1.0,
        endTime=1.0,
        xLim=(0.0, 4.0),
        Nx=5,
        Nt=4,
        u_init=u_init,
        h_init=h_init,
        gridType="A",
    )
    params_C = replace(
        params_A,
        gridType="C",
        alpha=0.5
    )

    #check inputs
    assert params_A.g == 9.8
    assert params_A.H == 1.0
    assert params_A.endTime == 1.0
    assert params_A.xLim == (0.0, 4.0)
    assert params_A.Nx == 5
    assert params_A.Nt == 4
    assert params_A .gridType == "A"
    assert params_A.alpha is None

    assert params_C.g == 9.8
    assert params_C.H == 1.0
    assert params_C.endTime == 1.0
    assert params_C.xLim == (0.0, 4.0)
    assert params_C.Nx == 5
    assert params_C.Nt == 4
    assert params_C.gridType == "C"
    assert params_C.alpha == 0.5

    #check derived parameters
    assert params_A.dx == pytest.approx(0.8)
    assert params_A.dt == pytest.approx(0.25)
    assert params_A.delta_ratio == pytest.approx(0.3125)
    assert params_A.wave_speed == pytest.approx(np.sqrt(9.8 * 1.0))
    assert params_A.c == pytest.approx(np.sqrt(9.8 * 1.0) * 0.3125)
    
    assert params_C.dx == pytest.approx(0.8)
    assert params_C.dt == pytest.approx(0.25)
    assert params_C.delta_ratio == pytest.approx(0.3125)
    assert params_C.wave_speed == pytest.approx(np.sqrt(9.8 * 1.0))
    assert params_C.c == pytest.approx(np.sqrt(9.8 * 1.0) * 0.3125)

    #check gridpoints and initial conditions
    np.testing.assert_allclose(params_A.times, [0.0, 0.25, 0.5, 0.75, 1.0])
    np.testing.assert_allclose(params_A.xh, [0.0, 0.8, 1.6, 2.4, 3.2])
    np.testing.assert_allclose(params_A.xu, [0.0, 0.8, 1.6, 2.4, 3.2])
    np.testing.assert_allclose(params_A.h0, [1.0, 1.008, 1.016, 1.024, 1.032])
    np.testing.assert_allclose(params_A.u0, [0.0, 0.08, 0.16, 0.24, 0.32])

    np.testing.assert_allclose(params_C.times, [0.0, 0.25, 0.5, 0.75, 1.0])
    np.testing.assert_allclose(params_C.xh, [0.0, 0.8, 1.6, 2.4, 3.2])
    np.testing.assert_allclose(params_C.xu, [0.4, 1.2, 2.0, 2.8, 3.6])
    np.testing.assert_allclose(params_C.h0, [1.0, 1.008, 1.016, 1.024, 1.032])
    np.testing.assert_allclose(params_C.u0, [0.04, 0.12, 0.2, 0.28, 0.36])


    #check M
    assert params_A.M is None
    assert params_C.M is not None
    assert params_C.M.shape == (5, 5)
    assert params_C.M[0, 0] == pytest.approx(1 + 2 * 0.5**2 * params_C.c**2)
    assert params_C.M[0, 1] == pytest.approx(-0.5**2 * params_C.c**2)
    assert params_C.M[1, 0] == pytest.approx(-0.5**2 * params_C.c**2)
    assert params_C.M[0, -1] == pytest.approx(-0.5**2 * params_C.c**2)
    assert params_C.M[-1, 0] == pytest.approx(-0.5**2 * params_C.c**2)