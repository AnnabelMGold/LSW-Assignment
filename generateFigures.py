'''
Generate and save the figures used in the report.

Initialises the parameter sets, runs the numerical schemes, calculates
diagnostic quantities and adds the analytical solution for comparison.
The requested figures are then generated using the plotting settings
defined in plotSettings.py and the figure-specific settings below, 
in addition to dispersion relation plots.
'''

from schemes import FBA, FBC, semi_implicit
from initialiseParams import initialiseParams
from simulation import diagnostics, add_analytical_results
from plotDiagnostics import compare_selected, plot_dispersion
from helperFunctions import print_mass_variations
from plotSettings import schemes_to_plot_options

#run elementary tests
import pytest
if __name__ == "__main__":
    pytest.main(["tests/", "-v"])

# Initialise the A-grid and C-grid parameter sets
params_A, params_C = initialiseParams()

# List of parameter set indices to include in the simulations
params_indices = [0,1,2,3]

# Pair each numerical scheme with the corresponding parameter sets
# FBA uses the A-grid; FBC and semi_implicit use the C-grid
schemes_with_params = {
    FBA: params_A,
    FBC: params_C,
    semi_implicit: params_C
}

# Run the numerical schemes and calculate the diagnostic quantities
# for each selected parameter set
results = diagnostics(schemes_with_params, params_indices)

# Calculate and print mass variations, if required
print_mass_variations(results)

# Add analytical results for comparison with the numerical schemes
results = add_analytical_results(results, params_C, params_indices)

# Specify the y-axis limits for each figure, indexed by property
# and the predefined scheme/parameter combination to be plotted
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

# Generate each requested figure
for prop, details in figure_settings.items():
    for figure, ylim in details.items():

        # Use scheme-based styling for the L2 error comparison
        # of parameter sets 0 and 1; use parameter-based styling otherwise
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

for i in params_indices:
    if i == 0:
        continue
    plot_dispersion(params_A[i].c)