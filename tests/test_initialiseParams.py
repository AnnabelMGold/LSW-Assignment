'''Checks that initialiseParams.py stores the inputs and calculates the 
derived variables correctly'''

from initialiseParams import initialiseParams
import pytest
import numpy as np

def test_initialiseParams():
    params_A, params_C = initialiseParams()

    #check inputs that are constant across all parameter sets
    for i in range(4):
        assert params_A[i].g == 10.0
        assert params_A[i].H == 10000.0
        assert params_A[i].xLim == (0.0, 8000000.0)
        assert params_A[i].gridType == "A"
        assert params_A[i].alpha == 0.5
        assert params_C[i].g == 10.0
        assert params_C[i].H == 10000.0
        assert params_C[i].xLim == (0.0, 8000000.0)
        assert params_C[i].gridType == "C"
        assert params_C[i].alpha == 0.5

    #check spatial discretisation
    for i in range(4):
        assert params_A[i].Nx == 40
        assert params_A[i].dx == pytest.approx(200000.0)
        assert params_C[i].Nx == 40
        assert params_C[i].dx == pytest.approx(200000.0)

    #check temporal discretisation
    expected_Nt = [5, 108, 216, 432]
    expected_dt = [21600.0, 1000.0, 500.0, 250.0]
    for i in range(4):  
        assert params_A[i].Nt == expected_Nt[i]
        assert params_A[i].dt == pytest.approx(expected_dt[i])
        assert params_C[i].Nt == expected_Nt[i]
        assert params_C[i].dt == pytest.approx(expected_dt[i])

    #check endTime and c
    for i in range(4):
        assert params_A[i].endTime == 108000.0
        assert params_C[i].endTime == 108000.0
    assert params_A[0].c == pytest.approx(108 / np.sqrt(10.0))
    assert params_A[1].c == pytest.approx(np.sqrt(10.0)/2)
    assert params_A[2].c == pytest.approx(np.sqrt(10.0)/4)
    assert params_A[3].c == pytest.approx(np.sqrt(10.0)/8)
    assert params_A[0].c == pytest.approx(108 / np.sqrt(10.0))
    assert params_C[1].c == pytest.approx(np.sqrt(10.0)/2)
    assert params_C[2].c == pytest.approx(np.sqrt(10.0)/4)
    assert params_C[3].c == pytest.approx(np.sqrt(10.0)/8)
