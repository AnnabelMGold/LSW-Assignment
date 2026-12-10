''''''

import numpy as np
from schemes import FBA, FBC, auxilliary
from storeVariables import Params

def test_FBA_FBC_aux_unit_params():
    '''tests if the FBA, FBC and auxiliary functions agree with the values calculated manually
        with g, H, delta_ratio = 1 and alpha = 1/2'''

    #create simple arrays for testing
    h_old = np.array([0, 0, 1, 0, 0])
    u_old = np.array([0, -1, 0, 0, 0])

    #initialise testing params
    params = Params(g = 1.0, 
                    H = 1.0, 
                    endTime = 5.0, 
                    xLim = (0.0, 5.0), 
                    Nx = 5,
                    Nt = 5,
                    h_init = lambda x: np.zeros_like(x),
                    u_init = lambda x: np.zeros_like(x),
                    gridType = "A",
                    alpha = 0.5)

    #check delta_ratio is 1 as intended
    assert params.delta_ratio == 1.0

    #move forward in time one step
    u_new_FBA, h_new_FBA = FBA(u_old, h_old, params)
    u_new_FBC, h_new_FBC = FBC(u_old, h_old, params)

    #create auxilliaries
    u_prime, h_prime = auxilliary(u_old, h_old, params)

    #what it should be
    expected_u_new_FBA = np.array([0, -1, 0, 0.25, -0.25])
    expected_h_new_FBA = np.array([0.5, 0, 0.5, 0, 0])
    expected_u_new_FBC = np.array([-1, 0, 0, 0, 0])
    expected_h_new_FBC = np.array([0, 1, 0, 0, 0])
    expected_u_prime = np.array([0, -1.5, 0.5, 0, 0])
    expected_h_prime = np.array([0, 1.25, -0.5, 0.25, 0])

    #check they match
    np.testing.assert_allclose(u_new_FBA, expected_u_new_FBA)
    np.testing.assert_allclose(h_new_FBA, expected_h_new_FBA)
    np.testing.assert_allclose(u_new_FBC, expected_u_new_FBC)
    np.testing.assert_allclose(h_new_FBC, expected_h_new_FBC)
    np.testing.assert_allclose(u_prime, expected_u_prime)
    np.testing.assert_allclose(h_prime, expected_h_prime)

def test_FBA_FBC_aux_delta_ratio_2():
    '''tests if the FBA and FBC functions agree with the values calculated manually
        with g = H = 1, delta_ratio = 2 and alpha = 1/2'''

    #initialise testing params
    params = Params(g = 1.0, 
                    H = 1.0, 
                    endTime = 10.0, 
                    xLim = (0.0, 5.0), 
                    Nx = 5,
                    Nt = 5,
                    h_init = lambda x: np.zeros_like(x),
                    u_init = lambda x: np.zeros_like(x),
                    gridType = "A",
                    alpha = 0.5)

    #check delta_ratio is 2 as intended
    assert params.delta_ratio == 2.0

    #create simple arrays for testing
    h_old = np.array([0, 0, 1, 0, 0])
    u_old = np.array([0, -1, 0, 0, 0])

    #move forward in time one step
    u_new_FBA, h_new_FBA = FBA(u_old, h_old, params)
    u_new_FBC, h_new_FBC = FBC(u_old, h_old, params)

    #create auxilliaries
    u_prime, h_prime = auxilliary(u_old, h_old, params)

    #what it should be
    expected_u_new_FBA = np.array([0, 0, 0, 0, -1])
    expected_h_new_FBA = np.array([1, 0, 0, 0, 0])
    expected_u_new_FBC = np.array([-4, 5, -2, 0, 0])
    expected_h_new_FBC = np.array([0, 2, -1, 0, 0])
    expected_u_prime = np.array([0, -2, 1, 0, 0])
    expected_h_prime = np.array([0, 3, -3, 1, 0])

    #check they match
    np.testing.assert_allclose(u_new_FBA, expected_u_new_FBA)
    np.testing.assert_allclose(h_new_FBA, expected_h_new_FBA)
    np.testing.assert_allclose(u_new_FBC, expected_u_new_FBC)
    np.testing.assert_allclose(h_new_FBC, expected_h_new_FBC)
    np.testing.assert_allclose(u_prime, expected_u_prime)
    np.testing.assert_allclose(h_prime, expected_h_prime)