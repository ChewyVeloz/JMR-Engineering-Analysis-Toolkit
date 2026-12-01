
"""JMR Engineering Analysis Toolkit.

Initial module: axial stress calculator.
"""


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


if __name__ == "__main__":
    print("JMR Engineering Analysis Toolkit")
  
    force = float(input("Enter applied force (N): "))
    area = float(input("Enter cross-sectional area (mm²): "))
    yield_strength = float(input("Enter material yield strength (MPa): "))

    stress = calculate_stress(force, area)
    factor_of_safety = calculate_factor_of_safety(stress, yield_strength)

    print(f"Force: {force} N")
    print(f"Area: {area} mm²")
    print(f"Average axial stress: {stress:.2f} MPa")
    print(f"Factor of Safety: {factor_of_safety:.2f}")

