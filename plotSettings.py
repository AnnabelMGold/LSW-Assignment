''' 
Stores the plotting settings: colours, linestyles and 
    (xlabel, ylabel, title, x_type,and y_scale) for each property 
    and predefined scheme and parameter combinations
'''

from schemes import FBA, FBC, semi_implicit

#colours and linestyles
colours = ['tab:orange', 'tab:green','tab:purple', 'black']
line_styles = ['-', '--', '-.', ':']

# Predefined scheme and parameter combinations
schemes_to_plot_options = {

    # Theoretical categories
    'unstable': {
        FBA: [0],
        FBC: [0, 1]
    },

    'stable': {
        FBA: [1, 2],
        FBC: [2],
        semi_implicit: [0, 1, 2],
        'Analytical': [2]
    },

    #all schemes
    'all': {
        FBA: [0, 1, 2],
        FBC: [0, 1, 2],
        semi_implicit: [0, 1, 2],
        'Analytical': [2]
    },

    # Individual parameter sets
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

    'params_01': {
            FBA: [0,1],
            FBC: [0,1],
            semi_implicit: [0,1],
            'Analytical': [1]
        },
}

# Plot settings for each property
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