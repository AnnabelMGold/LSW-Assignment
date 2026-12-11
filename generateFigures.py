'''Run this script to generate all the figures used in my report.'''

from schemes import FBA, FBC, semi_implicit
from initialiseParams import initialiseParams
from simulation import mass_max_final_vals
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

#get results for mass, max, final_val, and plot specified results
results = mass_max_final_vals(schemes_with_params, params_indices)
compare_selected(
    results,
    schemes_with_params,
    schemes_to_plot_options['params_2'],
    prop='max_h',
    ylim=[None, None],
    save_name='max_h_params_2',
    style_by='schemes',
)