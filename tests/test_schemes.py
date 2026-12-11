'''Tests the FBA, FBC, auxiliary and semi-implicit numerical schemes by
comparing their outputs after one time-step with values calculated manually.'''

import numpy as np
from schemes import FBA, FBC, auxilliary, semi_implicit
from storeVariables import Params
from dataclasses import replace

def test_FBA_FBC_aux_semi_implicit():
    '''Tests if the FBA, FBC, auxiliary and semi-implicit functions agree
        with the values calculated manually for delta_ratio = 1 and 2,
        with g = H = 1 and alpha = 1/2.'''

    # create simple arrays for testing
    h_old = np.array([0, 0, 1, 0, 0])
    u_old = np.array([0, -1, 0, 0, 0])

    # initialise testing params
    params_1 = Params(g=1.0,
                      H=1.0,
                      endTime=5.0,
                      xLim=(0.0, 5.0),
                      Nx=5,
                      Nt=5,
                      h_init=lambda x: np.zeros_like(x),
                      u_init=lambda x: np.zeros_like(x),
                      gridType="A",
                      alpha=0.5)
    params_2 = replace(params_1, endTime=10.0)

    # check delta_ratio is as intended
    assert params_1.delta_ratio == 1.0
    assert params_2.delta_ratio == 2.0

    # move forward in time one step
    u_new_FBA_1, h_new_FBA_1 = FBA(u_old, h_old, params_1)
    u_new_FBC_1, h_new_FBC_1 = FBC(u_old, h_old, params_1)
    u_new_semi_1, h_new_semi_1 = semi_implicit(u_old, h_old, params_1)

    u_new_FBA_2, h_new_FBA_2 = FBA(u_old, h_old, params_2)
    u_new_FBC_2, h_new_FBC_2 = FBC(u_old, h_old, params_2)
    u_new_semi_2, h_new_semi_2 = semi_implicit(u_old, h_old, params_2)

    
    #explicitly create auxiliaries too 
    u_prime_1, h_prime_1 = auxilliary(u_old, h_old, params_1)
    u_prime_2, h_prime_2 = auxilliary(u_old, h_old, params_2)


    # expected values for delta_ratio = 1
    expected_u_new_FBA_1 = np.array([0, -1, 0, 0.25, -0.25])
    expected_h_new_FBA_1 = np.array([0.5, 0, 0.5, 0, 0])
    expected_u_new_FBC_1 = np.array([-1, 0, 0, 0, 0])
    expected_h_new_FBC_1 = np.array([0, 1, 0, 0, 0])
    expected_u_prime_1 = np.array([0, -1.5, 0.5, 0, 0])
    expected_h_prime_1 = np.array([0, 1.25, -0.5, 0.25, 0])
    expected_h_new_semi_1 = np.array([0.146, 0.829, -0.171, 0.146, 0.049])
    expected_u_new_semi_1 = np.array([-0.3415, -1, 0.3415, 0.0485, -0.0485])
    #expected_u_new_semi_1 = more effort than it's worth calculating

    # expected values for delta_ratio = 2
    expected_u_new_FBA_2 = np.array([0, 0, 0, 0, -1])
    expected_h_new_FBA_2 = np.array([1, 0, 0, 0, 0])
    expected_u_new_FBC_2 = np.array([-4, 5, -2, 0, 0])
    expected_h_new_FBC_2 = np.array([0, 2, -1, 0, 0])
    expected_u_prime_2 = np.array([0, -2, 1, 0, 0])
    expected_h_prime_2 = np.array([0, 3, -3, 1, 0])
    expected_h_new_semi_2 = np.array([4/11, 10/11, -7/11, 2/11, 2/11])
    expected_u_new_semi_2 = np.array([-6/11, -5/11, 2/11, 0, -2/11])

    # check they match
    np.testing.assert_allclose(u_new_FBA_1, expected_u_new_FBA_1)
    np.testing.assert_allclose(h_new_FBA_1, expected_h_new_FBA_1)
    np.testing.assert_allclose(u_new_FBC_1, expected_u_new_FBC_1)
    np.testing.assert_allclose(h_new_FBC_1, expected_h_new_FBC_1)
    np.testing.assert_allclose(u_prime_1, expected_u_prime_1)
    np.testing.assert_allclose(h_prime_1, expected_h_prime_1)
    np.testing.assert_allclose(u_new_semi_1, expected_u_new_semi_1, atol=1e-3)
    np.testing.assert_allclose(h_new_semi_1, expected_h_new_semi_1, atol=1e-3)
    #tolerances changed because i rounded my calculations

    np.testing.assert_allclose(u_new_FBA_2, expected_u_new_FBA_2)
    np.testing.assert_allclose(h_new_FBA_2, expected_h_new_FBA_2)
    np.testing.assert_allclose(u_new_FBC_2, expected_u_new_FBC_2)
    np.testing.assert_allclose(h_new_FBC_2, expected_h_new_FBC_2)
    np.testing.assert_allclose(u_prime_2, expected_u_prime_2)
    np.testing.assert_allclose(h_prime_2, expected_h_prime_2)
    np.testing.assert_allclose(u_new_semi_2, expected_u_new_semi_2, atol=1e-12) 
    #tolerance changed from 0 to 1e-12 for floating point error
    np.testing.assert_allclose(h_new_semi_2, expected_h_new_semi_2)