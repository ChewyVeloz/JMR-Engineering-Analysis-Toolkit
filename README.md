
# JMR Engineering Analysis Toolkit

A Python-based mechanical engineering analysis project developed to automate fundamental engineering calculations.

## Features

- Engineering data visualization using Matplotlib
- Engineering materials library with automatic yield-strength selection
- Axial tensile and compressive stress calculations
- Simplified yield-based factor of safety
- Interactive engineering inputs
- Input validation and error handling
- Automated unit testing

## Engineering Calculations

### Axial Stress

Stress = Force / Cross-sectional Area

Input units:
- Force: Newtons (N)
- Area: Square millimeters (mm²)
- Stress: Megapascals (MPa)

### Factor of Safety

Factor of Safety = Yield Strength / Absolute Stress

This is a simplified uniaxial yield-based calculation, not a complete structural safety assessment.

## Requirements

- Matplotlib (install with: python -m pip install matplotlib)
- Python 3.14 or compatible Python 3 version
- Git

## Running the Application

Open a terminal in the project directory:

```bash
python main.py
```

Follow the prompts to enter force, area, and yield strength.

### Integrated Graph Generation

The main calculator supports engineering graph generation.

Run the application:

```bash
python main.py
```

Enter the applied force and cross-sectional area,
then select a material.

Supported materials:
- A36 Steel
- Aluminum 6061-T6
- Custom material yield strength

When prompted, enter `y` to generate the graph.

The graph is saved to:
`plots/stress_vs_force.png`

The project includes 26 automated tests.


### Material Selection

The application supports three material options:

1. A36 Steel — Reference yield strength: 250 MPa
2. Aluminum 6061-T6 — Reference yield strength: 276 MPa
3. Custom material — Enter your own yield strength

The calculator automatically retrieves reference yield strength
for predefined materials and uses it to calculate the factor of safety.

Material properties are educational references and must be
verified against applicable specifications before engineering use.

### Engineering Data Visualization

Generate an axial stress versus applied force graph:

```bash
python visualization.py
```

The program displays the graph and saves an image to:

`plots/stress_vs_force.png`

The graph includes:
- Axial stress versus applied force
- A36 Steel reference yield strength
- Engineering units and labeled axes

### Example Engineering Graph

![Axial Stress Analysis](plots/stress_vs_force.png)

Material properties are educational references and are not
certified design allowables.


## Automated Tests

Run the test suite:

```bash
python -m unittest -v
```

The current suite contains 26 automated tests.

## Development Roadmap

- Expand materials database with verified property sources
- Additional stress and strain calculations
- Engineering data visualization
- Technical report generation
- Graphical user interface

## Project Ownership

Developed and maintained by Jose Ramirez.

JMR Applied Technologies LLC

https://jmrappliedtechnologies.com


## Windows Desktop Application

The JMR Engineering Analysis Toolkit includes a graphical
desktop application developed with Python and Tkinter.

### Features

- Axial tensile and compressive stress calculations
- Yield-based factor of safety calculations
- A36 Steel and Aluminum 6061-T6 material selection
- Custom material yield strength
- Interactive stress-versus-force graph generation
- Automated PDF engineering analysis reports
- Input validation and error handling
- Reset Inputs functionality
- 27 automated unit and integration tests

### Running from Python

```bash
python gui.py
```

### Windows Executable

The Windows executable is packaged using PyInstaller.

Application:
JMR-Engineering-Analysis-Toolkit.exe

Users can run the packaged executable without separately
installing Python.

### Generated Engineering Files

Graphs are saved in:

Documents/JMR Engineering Analysis Toolkit/plots/

PDF reports are saved in:

Documents/JMR Engineering Analysis Toolkit/reports/

### Engineering Limitations

This software is intended for educational and preliminary
engineering calculations.

Material properties must be verified before professional use.

The software does not perform a complete structural safety
assessment, including buckling, fatigue, stress concentrations,
or other failure modes.

### Version

Version 1.0.0 - Initial Windows Desktop Release

Developed by JMR Applied Technologies LLC
https://jmrappliedtechnologies.com
