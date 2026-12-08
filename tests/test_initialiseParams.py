'''Checks that initialiseParams.py stores the inputs and calculates the 
derived variables correctly'''

from initialiseParams import initialiseParams
import pytest
import numpy as np

def test_initialiseParams():
    params_A, params_C = initialiseParams()

    #check inputs that are constant across all parameter sets
    for i in range(6):
        assert params_A[i].g == 10.0
        assert params_A[i].H == 10000.0
        assert params_A[i].xLim == (0.0, 8000000.0)
        assert params_A[i].gridType == "A"
        assert params_A[i].alpha is None#
        assert params_C[i].g == 10.0
        assert params_C[i].H == 10000.0
        assert params_C[i].xLim == (0.0, 8000000.0)
        assert params_C[i].gridType == "C"
        assert params_C[i].alpha is None

    #check spatial discretisation
    for i in range(5):
        assert params_A[i].Nx == 40
        assert params_A[i].dx == pytest.approx(200000.0)
        assert params_C[i].Nx == 40
        assert params_C[i].dx == pytest.approx(200000.0)
    assert params_A[5].Nx == 80
    assert params_A[5].dx == pytest.approx(100000.0)
    assert params_C[5].Nx == 80
    assert params_C[5].dx == pytest.approx(100000.0)

    #check temporal discretisation
    expected_Nt = [5, 108, 216, 80, 80, 160]
    expected_dt = [21600.0, 1000.0, 500.0, 100.0 * np.sqrt(10.0), 100.0 * np.sqrt(10.0), 50.0 * np.sqrt(10.0)]
    for i in range(6):  
        assert params_A[i].Nt == expected_Nt[i]
        assert params_A[i].dt == pytest.approx(expected_dt[i])
        assert params_C[i].Nt == expected_Nt[i]
        assert params_C[i].dt == pytest.approx(expected_dt[i])

    #check endTime and c
    for i in range(3):
        assert params_A[i].endTime == 108000.0
        assert params_C[i].endTime == 108000.0
    assert params_A[0].c == pytest.approx(108 / np.sqrt(10.0))
    assert params_A[1].c == pytest.approx(np.sqrt(10.0)/2)
    assert params_A[2].c == pytest.approx(np.sqrt(10.0)/4)
    for i in (3, 4, 5):
        assert params_A[i].endTime == pytest.approx(8000.0 * np.sqrt(10.0))
        assert params_A[i].c == pytest.approx(0.5)
        assert params_C[i].endTime == pytest.approx(8000.0 * np.sqrt(10.0))
        assert params_C[i].c == pytest.approx(0.5)
