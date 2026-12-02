import numpy as np
import pytest
from storeVariables import Params

def u_init(x):
    return 0.1 * x


def h_init(x):
    return 1.0 + 0.01 * x

def test_params():
    params = Params(
        g=9.8,
        H=1.0,
        endTime=1.0,
        xLim=(0.0, 4.0),
        Nx=5,
        Nt=4,
        u_init=u_init,
        h_init=h_init,
        gridType="C",
        alpha=0.5,
    )

    #check inputs
    assert params.g == 9.8
    assert params.H == 1.0
    assert params.endTime == 1.0
    assert params.xLim == (0.0, 4.0)
    assert params.Nx == 5
    assert params.Nt == 4
    assert params.gridType == "C"
    assert params.alpha == 0.5

    #check derived parameters
    assert params.dx == pytest.approx(0.8)
    assert params.dt == pytest.approx(0.25)
    assert params.delta == pytest.approx(0.3125)
    assert params.c == pytest.approx(np.sqrt(9.8 * 1.0) * 0.3125)

    #check initial conditions
    np.testing.assert_allclose(params.h0, [1.0, 1.008, 1.016, 1.024, 1.032])
    np.testing.assert_allclose(params.u0, [0.04, 0.12, 0.2, 0.28, 0.36])

    assert params.M is not None
    assert params.M.shape == (5, 5)
    assert params.M[0, 0] == pytest.approx(1 + 2 * 0.5**2 * params.c**2)
    assert params.M[0, 1] == pytest.approx(-0.5**2 * params.c**2)
    assert params.M[1, 0] == pytest.approx(-0.5**2 * params.c**2)