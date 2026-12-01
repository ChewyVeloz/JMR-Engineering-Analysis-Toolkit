
"""JMR Engineering Analysis Toolkit.

Initial module: axial stress calculator.
"""
import math


def calculate_stress(force_n, area_mm2):
    """Return average axial stress in MPa."""
    if area_mm2 <= 0:
        raise ValueError("Area must be positive.")

    return force_n / area_mm2

def calculate_factor_of_safety(stress_mpa, yield_strength_mpa):
    """Calculate a simplified yield-based factor of safety."""
    if yield_strength_mpa <= 0:
        raise ValueError("Yield strength must be positive.")

    if stress_mpa == 0:
        raise ValueError("Stress must be nonzero.")

    return yield_strength_mpa / abs(stress_mpa)


def read_number(prompt, positive=False, nonzero=False):
    """Read and validate a numeric input."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if not math.isfinite(value):
            print("Please enter a finite number.")
        elif positive and value <= 0:
            print("Value must be greater than zero.")
        elif nonzero and value == 0:
            print("Value cannot be zero.")
        else:
            return value

if __name__ == "__main__":
    print("JMR Engineering Analysis Toolkit")
  
    force = read_number("Enter applied force (N): ", nonzero=True)
    area = read_number("Enter cross-sectional area (mm²): ", positive=True)
    yield_strength = read_number("Enter material yield strength (MPa): ", positive=True)


    stress = calculate_stress(force, area)
    factor_of_safety = calculate_factor_of_safety(stress, yield_strength)

    print(f"Force: {force} N")
    print(f"Area: {area} mm²")
    print(f"Average axial stress: {stress:.2f} MPa")
    print(f"Factor of Safety: {factor_of_safety:.2f}")

