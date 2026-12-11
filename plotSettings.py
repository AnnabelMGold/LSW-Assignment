''' 
Stores the plotting settings:
    (xlabel, ylabel, title, x_type,and y_scale) for each property 
    linestyle for each scheme
    colour for each paramter index
'''

from schemes import FBA, FBC, semi_implicit

scheme_styles = {
    FBA: '-.',
    FBC: '--',
    semi_implicit: '-'
}

param_colours = {
    0: 'tab:green',
    1: 'tab:blue',
    2: 'tab:orange'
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
        'yscale': 'log'
    },
    'final_u': {
        'xlabel': 'Position x',
        'ylabel': 'Velocity',
        'title': 'Final velocity profiles',
        'x_type': 'xu',
        'yscale': 'linear'
    }
}