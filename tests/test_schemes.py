''''''

import numpy as np
from schemes import FBA, FBC

def test_FBA_FBC_unit_params():
    '''tests if the FBA and FBC functions agree with the values calculated manually
        with g, H and delta_ratio = 1'''

    #create simple arrays for testing
    h_old = np.array([0, 0, 1, 0, 0])
    u_old = np.array([0, -1, 0, 0, 0])

    #move forward in time one step
    u_new_FBA, h_new_FBA = FBA(u_old, h_old, 1.0, 1.0, 1.0)
    u_new_FBC, h_new_FBC = FBC(u_old, h_old, 1.0, 1.0, 1.0)

    #what it should be
    expected_u_new_FBA = np.array([0, -1, 0, 0.25, -0.25])
    expected_h_new_FBA = np.array([0.5, 0, 0.5, 0, 0])
    expected_u_new_FBC = np.array([-1, 0, 0, 0, 0])
    expected_h_new_FBC = np.array([0, 1, 0, 0, 0])

    #check they match
    np.testing.assert_allclose(u_new_FBA, expected_u_new_FBA)
    np.testing.assert_allclose(h_new_FBA, expected_h_new_FBA)
    np.testing.assert_allclose(u_new_FBC, expected_u_new_FBC)
    np.testing.assert_allclose(h_new_FBC, expected_h_new_FBC)

def test_FBA_FBC_delta_ratio_2():
    '''tests if the FBA and FBC functions agree with the values calculated manually
        with g = H = 1 and delta_ratio = 2'''

    #create simple arrays for testing
    h_old = np.array([0, 0, 1, 0, 0])
    u_old = np.array([0, -1, 0, 0, 0])

    #move forward in time one step
    u_new_FBA, h_new_FBA = FBA(u_old, h_old, 2.0, 1.0, 1.0)
    u_new_FBC, h_new_FBC = FBC(u_old, h_old, 2.0, 1.0, 1.0)

    #what it should be
    expected_u_new_FBA = np.array([0, 0, 0, 0, -1])
    expected_h_new_FBA = np.array([1, 0, 0, 0, 0])
    expected_u_new_FBC = np.array([-4, 5, -2, 0, 0])
    expected_h_new_FBC = np.array([0, 2, -1, 0, 0])

    #check they match
    np.testing.assert_allclose(u_new_FBA, expected_u_new_FBA)
    np.testing.assert_allclose(h_new_FBA, expected_h_new_FBA)
    np.testing.assert_allclose(u_new_FBC, expected_u_new_FBC)
    np.testing.assert_allclose(h_new_FBC, expected_h_new_FBC)