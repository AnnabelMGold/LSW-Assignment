'''Checks that helperFunctions.py functions return the expected values.'''

import numpy as np
import pytest
from helperFunctions import alternating, cosBell, zero, l2error


def test_helpers():
    test = np.linspace(0, 9, 19)
    expected_cosBell = np.array([0.,   0.,   0.,   0.,   0.,   0.,   0.,   
                                 0.25, 0.75, 1.,   0.75, 0.25, 0.,   0.,
                                0.,   0.,   0.,   0.,   0.  ])
    expected_alternating = np.array([ 1., -1.,  1., -1.,  1., -1.,  1., -1.,  1.,
                                    -1.,  1., -1.,  1., -1.,  1., -1.,
                                     1., -1.,  1.])

    assert np.shape(alternating(test)) == np.shape(test)
    assert np.shape(zero(test)) == np.shape(test)
    assert np.shape(cosBell(9)(test)) == np.shape(test)
    np.testing.assert_allclose(alternating(test), expected_alternating)
    np.testing.assert_allclose(zero(test), np.zeros(19))
    np.testing.assert_allclose(cosBell(9)(test), expected_cosBell)
    assert np.isclose(l2error(cosBell(9)(test), alternating(test)), 1.0575542788)