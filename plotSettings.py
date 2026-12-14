
'''
Stores the plotting settings used throughout the numerical experiments.

Includes:
    - Colour and line-style options for distinguishing schemes and
      parameter sets.
    - Predefined combinations of numerical schemes and parameter sets
      to include in each figure.
    - Axis labels, titles, x-axis data types and y-axis scales for
      each diagnostic property.
'''

from schemes import FBA, FBC, semi_implicit


# Available colours and line styles for distinguishing plotted datasets
colours = ['tab:orange', 'tab:green','tab:purple', 'tab:cyan', 'black']
line_styles = ['-', '--', ':', '-.']


# Predefined combinations of numerical schemes and parameter sets.
# Each key identifies a group of experiments to be plotted.
# The values specify which parameter indices to include for each scheme.
schemes_to_plot_options = {

    # Theoretical categories
    'unstable': {
        FBA: [0],
        FBC: [0, 1]
    },

    'stable': {
        FBA: [1, 2, 3],
        FBC: [2, 3],
        semi_implicit: [0, 1, 2, 3],
        'Analytical': [3]
    },

    # All schemes and parameter sets
    'all': {
        FBA: [0, 1, 2, 3],
        FBC: [0, 1, 2, 3],
        semi_implicit: [0, 1, 2, 3],
        'Analytical': [3]
    },

    # Individual parameter sets
    'params_3': {
            FBA: [3],
            FBC: [3],
            semi_implicit: [3],
            'Analytical': [3]
        },

    'params_2': {
        FBA: [2],
        FBC: [2],
        semi_implicit: [2],
        'Analytical': [2]
    },

    'params_1': {
        FBA: [1],
        FBC: [1],
        semi_implicit: [1],
        'Analytical': [1]
    },

    'params_0': {
        FBA: [0],
        FBC: [0],
        semi_implicit: [0],
        'Analytical': [2]
    },

    # Pairs of parameter sets
    'params_01': {
        FBA: [0,1],
        FBC: [0,1],
        semi_implicit: [0,1],
        'Analytical': [1]
    },

    'params_23': {
            FBA: [2,3],
            FBC: [2,3],
            semi_implicit: [2,3],
            'Analytical': [3]
        },

    # Comparisons involving selected numerical schemes
    'semi_implicit' : {
        semi_implicit: [0,1,2, 3],
        'Analytical': [3]
    },

    'stable_FBA_FBC' :{
        FBA: [1, 2, 3],
        FBC: [2, 3],
        'Analytical': [3]
    },

    'FBA' :{
        FBA: [0, 1, 2, 3],
        'Analytical': [3]
    },
    
    'FBC' :{
        FBC: [0, 1, 2, 3],
        'Analytical': [3]
    },
}


# Plotting settings for each diagnostic property.
# x_type determines which spatial or temporal coordinates are used.
# yscale determines the scale of the vertical axis.
plot_properties = {
    'max_h': {
        'xlabel': 'Time',
        'ylabel': 'Maximum height',
        'title': 'Maximum height against time',
        'x_type': 'time',
        'yscale': 'log'
    },
    'mass': {
        'xlabel': 'Time',
        'ylabel': 'Mass',
        'title': 'Mass against time',
        'x_type': 'time',
        'yscale': 'linear'
    },
    'final_h': {
        'xlabel': 'Position x',
        'ylabel': 'Height deviation',
        'title': 'Final height profiles',
        'x_type': 'xh',
        'yscale': 'linear'
    },
    'final_u': {
        'xlabel': 'Position x',
        'ylabel': 'Velocity',
        'title': 'Final velocity profiles',
        'x_type': 'xu',
        'yscale': 'linear'
    },
    'l2_error': {
        'xlabel': 'Time',
        'ylabel': r'Relative $\ell_2$ error',
        'title': r'Relative $\ell_2$ error against time',
        'x_type': 'time',
        'yscale': 'log'
    },
}
