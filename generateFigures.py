'''Run this script to generate all the figures used in my report.'''

import numpy as np
from schemes import FBA, FBC, semi_implicit
from initialiseParams import initialiseParams
from simulation import diagnostics, add_analytical_results
from plotDiagnostics import compare_selected
from plotSettings import schemes_to_plot_options


#generate params
params_A, params_C = initialiseParams()

#list of indices of the params_A/C to compare
params_indices = [0,1,2,3]

#list of schemes (callable with inputs u_old, h_old, params) to compare
#(pair them with the right gridtype (A or C))
schemes_with_params = {
    FBA: params_A,
    FBC: params_C,
    semi_implicit: params_C
}

#get results for mass, max, final_vals
results = diagnostics(schemes_with_params, params_indices)

#mass variations
#print_mass_variations(results)

#add analytic results
results = add_analytical_results(results, params_C, params_indices)

#y-lims for each of the graphs, indexed by property then param set
figure_settings = {
    'l2_error': {
        'params_01': (0.05, 1e1),
        'params_23': (1e-2, None),
    },
    'max_h': {
        'semi_implicit': (None, None),
        'FBA': (0.3, 1.5),
        'FBC': (0.3, 1.5),
    },
    'final_h': {
        'stable': (None, None),
    }
}

for prop, details in figure_settings.items():
    for figure, ylim in details.items():

        if prop == 'l2_error' and figure == 'params_01':
            style = 'schemes'
        else:
            style = 'params'

        compare_selected(
            results,
            schemes_with_params,
            schemes_to_plot_options[figure],
            prop=prop,
            ylim=ylim,
            save_name=f'{prop}_{figure}',
            style_by=style,
        )