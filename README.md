
# JMR Engineering Analysis Toolkit

A Python-based mechanical engineering analysis project developed to automate fundamental engineering calculations.

## Features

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

- Python 3.14 or compatible Python 3 version
- Git
- No external Python packages required

## Running the Application

Open a terminal in the project directory:

```bash
python main.py
```

Follow the prompts to enter force, area, and yield strength.

## Automated Tests

Run the test suite:

```bash
python -m unittest -v
```

The current suite contains 13 automated tests.

## Development Roadmap

- Material properties database
- Additional stress and strain calculations
- Engineering data visualization
- Technical report generation
- Graphical user interface

## Project Ownership

Developed and maintained by Jose Ramirez.

JMR Applied Technologies LLC

https://jmrappliedtechnologies.com
