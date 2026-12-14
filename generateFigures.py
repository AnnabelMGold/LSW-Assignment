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
params_indices = [0,1,2]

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
ylims_list = {
    'l2_error': {
        'params_01': (0.05, 1e1),
        'params_2': (1e-2, None),
    },
    'max_h': {
        'params_0': (None, 1e2),
        'params_1': (0.2, 2),
        'params_2': (0.3, 1.1),
        'params_01': (0.2, 1e1)
    },
    'final_h': {
        'params_01': (-0.5, 0.75),
        'params_2': (None, None),
        'stable' : (None, None),
    }
}

for prop, details in ylims_list.items():
    for params, ylim in details.items():
        compare_selected(
            results,
            schemes_with_params,
            schemes_to_plot_options[params],
            prop=prop,
            ylim=ylim,
            save_name=f'{prop}_{params}',
            style_by='schemes',
        )