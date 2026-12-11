'''Run this script to generate all the figures used in my report.'''

import numpy as np
from schemes import FBA, FBC, semi_implicit
from initialiseParams import initialiseParams
from simulation import mass_max_final_vals, add_analytical_results
from plotDiagnostics import compare_selected
from helperFunctions import print_mass_variations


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
results = mass_max_final_vals(schemes_with_params, params_indices)

#mass variations
#print_mass_variations(results)

#add analytic results
results = add_analytical_results(results, params_C, params_indices)

#the y-lims for each of the graphs, indexed by property then param set
ylim_list = { 
    'max_h': {
        0: (None, 1e2),
        1: (0.2, 2),
        2: (0.3, 1.1)
    },
    'final_h': {
        0: (-0.2, 0.75),
        1: (-0.5, 0.75),
        2: (None, None)
    }
}

# for prop in ['max_h','final_h']:
#     for i in range(3):
#         compare_selected(
#             results,
#             schemes_with_params,
#             schemes_to_plot_options[f'params_{i}'],
#             prop=prop,
#             ylim=ylim_list[prop][i],
#             save_name=f'{prop}_params_{i}',
#             style_by='schemes',
#         )

# for prop in ['final_u, final_u']:
#     compare_selected(
#                 results,
#                 schemes_with_params,
#                 schemes_to_plot_options['stable'],
#                 prop=prop,
#                 ylim=[None, None],
#                 save_name=f'{prop}_stable',
#                 style_by='schemes',
#             )