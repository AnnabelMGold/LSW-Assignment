'''
Contains functions to plot numerical data, compare selected numerical
schemes and parameter sets and plot dispersion relations.

Functionalities include:
    - Plot multiple datasets on shared axes with optional styling.
    - Select and compare diagnostic properties for specified schemes
      and parameter sets.
    - Include analytical solutions in comparisons where appropriate.
    - Save generated figures to the plots directory.
    - Plot dispersion relations.
'''

import numpy as np
import matplotlib.pyplot as plt
from plotSettings import plot_properties, colours, line_styles
from schemes import FBA, semi_implicit
from helperFunctions import dispersion_FBA, dispersion_FBC, dispersion_CN


def plot_data(x_data, y_data, labels, xlabel, ylabel, title,
              styles = None, yscale='linear', xscale='linear', ylim=None,
              xlim=None, legend_outside=True, figsize=(8, 4),
              save_name=None):
    '''
    Plots multiple datasets on the same axes, with a legend and optional
    formatting and styling.

    Parameters:
        x_data (list):
            List of arrays containing the x-axis coordinates for each dataset.

        y_data (list):
            List of arrays containing the corresponding y-axis values.

        labels (list):
            List of strings specifying the legend label for each dataset.

        xlabel (str):
            Label for the x-axis.

        ylabel (str):
            Label for the y-axis.

        title (str):
            Title of the plot.

        styles (list or None):
            List of dictionaries specifying the plotting style for each
            dataset, e.g. line colour and line style.
            If None, Matplotlib's default plotting styles are used.

        yscale (str):
            Scale of the y-axis ('linear', 'log' or 'symlog').
            Defaults to 'linear'.

        xscale (str):
            Scale of the x-axis ('linear', 'log' or 'symlog').
            Defaults to 'linear'.

        ylim (tuple or None):
            Optional tuple specifying the minimum and maximum y-axis limits.

        xlim (tuple or None):
            Optional tuple specifying the minimum and maximum x-axis limits.

        legend_outside (bool):
            Specifies whether the legend should be positioned outside
            the plot. If True, the legend is placed to the right of the axes.

        figsize (tuple):
            Tuple specifying the figure dimensions in inches.
            Defaults to (10, 5).

        save_name (str or None):
            Optional filename for saving the figure in the plots directory.
            If None, the figure is not saved.

    Returns:
        fig:
            Matplotlib figure object containing the plot.

        ax:
            Matplotlib axes object containing the plotted datasets.
    '''

    fig, ax = plt.subplots(figsize=figsize)

    # Plot each dataset using its corresponding label and optional style
    for j, (x, y, label) in enumerate(zip(x_data, y_data, labels)):
        if styles is not None:
            ax.plot(x, y, label=label, **styles[j])
        else:
            ax.plot(x, y, label=label)

    # Set axis labels and plot title
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)

    # Set the axis scales
    ax.set_xscale(xscale)
    ax.set_yscale(yscale)

    # Apply axis limits if specified
    if xlim is not None:
        ax.set_xlim(xlim)

    if ylim is not None:
        ax.set_ylim(ylim)

    # Display gridlines
    ax.grid(which='both')

    # Add the legend, either inside or outside the plotting area
    if labels:
        if legend_outside:
            ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1))
        else:
            ax.legend()

    plt.tight_layout()

    # Save the figure if a filename has been provided
    if save_name is not None:
        import os
        os.makedirs('plots', exist_ok=True)
        fig.savefig(f'plots/{save_name}.png', bbox_inches='tight', dpi=300)

    plt.show()

    return fig, ax


def compare_selected(results, schemes_with_params, schemes_to_plot, prop,
                     plot_properties=plot_properties,
                     colours=colours, line_styles=line_styles,
                     style_by='params',
                     ylim=None, save_name=None):
    '''
    Plots a selected diagnostic property for specified numerical schemes
    and parameter sets. Optionally includes the analytical solution.

    Data and plotting coordinates are extracted from the results dictionary
    and the corresponding parameter sets. Colours and line styles can be
    assigned according to either the numerical schemes or parameter sets.

    For L2 error plots, the initial time (t = 0) is excluded so that zero
    initial errors do not interfere with the logarithmic y-axis.

    Parameters:
        results (dict):
            Nested dictionary containing the numerical results generated
            by diagnostics(), optionally extended with analytical results
            using add_analytical_results().

        schemes_with_params (dict):
            Dictionary pairing each numerical scheme (callable) with its
            corresponding list of parameter sets.

        schemes_to_plot (dict):
            Dictionary specifying which parameter indices to plot for each
            scheme. Can also include 'Analytical' as a key to include the
            analytical solution.

            For example:
                {FBA: [0, 1, 2], FBC: [2], 'Analytical': [0]}

            The analytical solution's plotting coordinates are taken from
            the A-grid parameters (FBA), regardless of which numerical
            schemes are included in the comparison.

        prop (str):
            Diagnostic property to plot. Must be one of:
            'max_h', 'mass', 'final_h', 'final_u' or 'l2_error'.

        plot_properties (dict):
            Dictionary containing the plotting settings for each property,
            including axis labels, title, x-axis data type and y-axis scale.

        colours (list):
            List of colours available for distinguishing datasets.

        line_styles (list):
            List of line styles available for distinguishing datasets.

        style_by (str):
            Specifies how colours and line styles are assigned.

            If 'params', parameter sets determine the colour and schemes
            determine the line style.

            If 'schemes', schemes determine the colour and parameter sets
            determine the line style.

        ylim (tuple or None):
            Optional tuple specifying the minimum and maximum y-axis limits.

        save_name (str or None):
            Optional filename for saving the plot. If None, the figure
            is not saved.

    Returns:
        None:
            Generates and displays a plot of the selected property for
            all specified scheme and parameter set combinations.
    '''

    # Get the plotting settings for the selected diagnostic property
    settings = plot_properties[prop]

    # Initialise lists to store the data and plotting information
    x_data = []
    y_data = []
    labels = []
    styles = []

    # Identify all unique parameter indices selected for plotting
    selected_params = sorted(set(
        i
        for indices in schemes_to_plot.values()
        for i in indices
    ))

    # Assign a unique line-style index to each selected parameter set
    param_styles = {
        param: j for j, param in enumerate(selected_params)
    }

    # Extract the requested datasets from the results dictionary
    for scheme, indices in schemes_to_plot.items():

        # Skip the analytical solution when plotting L2 error
        if prop == 'l2_error' and scheme == 'Analytical':
            continue

        for i in indices:

            # Retrieve the appropriate parameters and construct the legend label
            if scheme == 'Analytical':
                # Use A-grid parameters for the analytical solution,
                # regardless of which numerical schemes are being plotted.
                params = schemes_with_params[FBA][i]
                label = 'Analytical solution'
            else:
                params = schemes_with_params[scheme][i]
                if scheme == semi_implicit and params.alpha == 0.5:
                    #labels the legend with CN for Crank-Nicolson
                    label = f'CN, c = {params.c:.3g}'
                else:
                    label = f'{scheme.__name__}, c = {params.c:.3g}'

            # Select the appropriate x-axis coordinates for the property
            if settings['x_type'] == 'time':
                x = params.times
            elif settings['x_type'] == 'xh':
                x = params.xh
            elif settings['x_type'] == 'xu':
                x = params.xu

            # Retrieve the corresponding y-axis data
            y = results[scheme][i][prop]

            # Exclude the initial time (t = 0) when plotting L2 error
            # because the initial relative error is zero and cannot be
            # displayed on a logarithmic y-axis.
            if prop == 'l2_error':
                x = x[1:]
                y = y[1:]

            # Store the extracted coordinates, values and legend label
            x_data.append(x)
            y_data.append(y)
            labels.append(label)

            # Identify the position of the current scheme in the plotting dictionary
            scheme_index = list(schemes_to_plot).index(scheme)

            # Assign colours and line styles according to the selected option
            if style_by == 'params':
                colour_index = i
                linestyle_index = scheme_index

            elif style_by == 'schemes':
                colour_index = scheme_index
                linestyle_index = param_styles[i]

            else:
                raise ValueError("style_by must be 'params' or 'schemes'")

            # Store the plotting style for the current dataset
            # The analytical solution always uses a black dot-dash line
            if scheme == 'Analytical':
                styles.append({
                    'color': 'black',
                    'linestyle': '-.'
                })
            else:
                styles.append({
                    'color': colours[colour_index],
                    'linestyle': line_styles[linestyle_index]
                })

    # Generate the plot using the extracted data and plotting settings
    plot_data(
        x_data=x_data,
        y_data=y_data,
        labels=labels,
        xlabel=settings['xlabel'],
        ylabel=settings['ylabel'],
        title=settings['title'],
        styles=styles,
        yscale=settings['yscale'],
        ylim=ylim,
        save_name=save_name
    )

def plot_dispersion(c):
    """
    Plot the dimensionless dispersion relations for the
    Forward-Backward A-grid, Forward-Backward C-grid
    and Crank-Nicolson schemes.

    For Courant numbers greater than 2, only the
    Crank-Nicolson and analytical relations are plotted.

    Parameters
    ----------
    c : float
        Courant number.

    Returns
    -------
    fig, ax : Matplotlib figure and axes.
    """

    # Dimensionless wavenumber, from zero to the grid scale
    x = np.linspace(0, np.pi, 500)

    # Calculate the dispersion relations
    y_FBA = dispersion_FBA(x, c)
    y_FBC = dispersion_FBC(x, c)
    y_CN = dispersion_CN(x, c)

    # Analytical dispersion relation
    y_exact = x

    # Collect all data
    x_data = [x, x, x, x]
    y_data = [y_FBA, y_FBC, y_CN, y_exact]

    labels = ["FBA", "FBC", "CN", "Analytical"]

    styles = [
        {"linestyle": "-", "linewidth": 1.5},
        {"linestyle": "-", "linewidth": 1.5},
        {"linestyle": "-", "linewidth": 1.5},
        {"linestyle": "--", "color": "black", "linewidth": 1.2}
    ]

    # Select which dispersion relations to plot
    # For Courant numbers greater than 2, only the Crank-Nicolson and 
    # analytical relations are plotted.
    if c > 2:
        indices = [2, 3]  # CN and analytical
    else:
        indices = [0, 1, 2, 3]  # All schemes

    x_data = [x_data[i] for i in indices]
    y_data = [y_data[i] for i in indices]
    labels = [labels[i] for i in indices]
    styles = [styles[i] for i in indices]

    # Plot
    fig, ax = plot_data(
        x_data=x_data,
        y_data=y_data,
        labels=labels,
        xlabel=r"$k\Delta x$",
        ylabel=r"$\omega\Delta t/c$",
        title=f"Numerical dispersion relations (c = {c:.3g})",
        styles=styles,
        xlim=(0, np.pi),
        ylim=(0, np.pi),
        legend_outside=False,
        figsize=(4, 4),
        save_name=f'dispersion_{c:.3g}'
    )

    return fig, ax