'''Checks that the initial condition functions in helperFunctions.py return the expected values
    and that l2 error calculation works correctly.'''

import numpy as np
from helperFunctions import (cosBell, alternating, zero, l2error, update_array,
                              forward_difference, centred_difference, backward_difference)
#note: doesn't test analytical solution


def test_init_and_l2_helpers():
    '''Checks that the initial condition functions in helperFunctions.py return the expected values
        and that l2 error calculation works correctly.'''

    #set up test array and expected values
    test = np.linspace(0, 9, 19)
    expected_cosBell = np.array([0.,   0.,   0.,   0.,   0.,   0.,   0.,   
                                 0.25, 0.75, 1.,   0.75, 0.25, 0.,   0.,
                                0.,   0.,   0.,   0.,   0.  ])
    expected_alternating = np.array([ 1., -1.,  1., -1.,  1., -1.,  1., -1.,  1.,
                                    -1.,  1., -1.,  1., -1.,  1., -1.,
                                     1., -1.,  1.])

    #check that the initial condition functions return arrays of the correct shape 
    assert np.shape(alternating(test)) == np.shape(test)
    assert np.shape(zero(test)) == np.shape(test)
    assert np.shape(cosBell(9)(test)) == np.shape(test)

    #check that the initial condition functions return the expected values
    np.testing.assert_allclose(alternating(test), expected_alternating)
    np.testing.assert_allclose(zero(test), np.zeros(19))
    np.testing.assert_allclose(cosBell(9)(test), expected_cosBell)

    #check that the l2error function returns the expected value
    assert np.isclose(l2error(cosBell(9)(test), alternating(test)), 1.0575542788)

def test_differences_constant():
    '''tests that a constant array gives zero differences'''

    array = np.ones(6) * 5
    expected = np.zeros(6)

    np.testing.assert_allclose(forward_difference(array), expected)
    np.testing.assert_allclose(backward_difference(array), expected)
    np.testing.assert_allclose(centred_difference(array), expected)

def test_differences_linear():
    '''tests that a linear array gives expected differences, including the periodicity'''
    array = np.array([0,1,2,3,4,5])

    expected_forward = np.array([1, 1, 1, 1, 1, -5])
    expected_backward = np.array([-5, 1, 1, 1, 1, 1])
    expected_centred = np.array([-4, 2, 2, 2, 2, -4])

    np.testing.assert_allclose(forward_difference(array), expected_forward)
    np.testing.assert_allclose(backward_difference(array), expected_backward)
    np.testing.assert_allclose(centred_difference(array), expected_centred)

def test_differences_direction():
    '''tests that differences move a unit in the correct direction'''
    array = np.array([0, 0, 0, 1, 0, 0])

    expected_forward = np.array([0, 0, 1, -1, 0, 0])
    expected_backward = np.array([0, 0, 0, 1, -1, 0])
    expected_centred = np.array([0, 0, 1, 0, -1, 0])

    np.testing.assert_allclose(forward_difference(array), expected_forward)
    np.testing.assert_allclose(backward_difference(array), expected_backward)
    np.testing.assert_allclose(centred_difference(array), expected_centred)