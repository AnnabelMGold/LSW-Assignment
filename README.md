Linear Shallow Water Equations

RUN THIS FILE: generateFigures.py

This code implements and investigates numerical schemes for the linear shallow water equations (LSWE).

Files
storeVariables.py – Stores simulation parameters and calculates derived variables.
initialiseParams.py – Defines the parameter sets used in the experiments.
helperFunctions.py – Contains helper functions, including finite differences, initial conditions and the analytical solution.
schemes.py – Implements the FBA, FBC and semi-implicit numerical schemes.
simulation.py – Runs simulations and calculates diagnostic quantities, including mass, maximum height and relative (\ell_2) error.
plotSettings.py and plotDiagnostics.py – Define plotting settings and functions for comparing results.
generateFigures.py – Runs the experiments and generates the figures used in the report.

Tests
The test files check the basic functionality of the first four modules: storeVariables.py, initialiseParams.py, helperFunctions.py and schemes.py.

Run the tests using:

bash
python -m pytest -v

Generating figures

Run generateFigures.py to perform the simulations and generate the figures. Plots are saved in the plots directory.