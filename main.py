
"""JMR Engineering Analysis Toolkit.

Initial module: axial stress calculator.
"""


def calculate_stress(force_n, area_mm2):
    """Return average axial stress in MPa."""
    if area_mm2 <= 0:
        raise ValueError("Area must be positive.")

    return force_n / area_mm2


if __name__ == "__main__":
    print("JMR Engineering Analysis Toolkit")
  
    force = float(input("Enter applied force (N): "))
    area = float(input("Enter cross-sectional area (mm²): "))

    stress = calculate_stress(force, area)

    print(f"Force: {force} N")
    print(f"Area: {area} mm²")
    print(f"Average axial stress: {stress:.2f} MPa")
