
"""JMR Engineering Analysis Toolkit.

Initial module: axial stress calculator.
"""
import math
from materials import get_material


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
    print("\nSelect a material:")
    print("1. A36 Steel")
    print("2. Aluminum 6061-T6")
    print("3. Enter custom yield strength")

    while True:
        selection = input("Enter selection (1-3): ").strip()

        if selection == "1":
            material_name = "A36 Steel"
        elif selection == "2":
            material_name = "Aluminum 6061-T6"
        elif selection == "3":
            yield_strength = read_number(
                "Enter material yield strength (MPa): ",
                positive=True
            )
            break
        else:
            print("Invalid selection. Please enter 1, 2, or 3.")
            continue

        material = get_material(material_name)
        yield_strength = material["yield_strength_mpa"]

        print(f"Selected material: {material_name}")
        print(f"Reference yield strength: {yield_strength} MPa")
        print(material["note"])
        break


    stress = calculate_stress(force, area)
    factor_of_safety = calculate_factor_of_safety(stress, yield_strength)

    print(f"Force: {force} N")
    print(f"Area: {area} mm²")
    print(f"Average axial stress: {stress:.2f} MPa")
    print(f"Factor of Safety: {factor_of_safety:.2f}")


    while True:
        graph_choice = input(
            "\nGenerate stress-versus-force graph? (y/n): "
        ).strip().lower()

        if graph_choice in ("y", "yes"):
            from visualization import plot_stress_vs_force

            if selection == "3":
                graph_material = "Custom Material"
            else:
                graph_material = material_name

            plot_stress_vs_force(
                area_mm2=area,
                material_name=graph_material,
                yield_strength_mpa=yield_strength
            )
            break

        elif graph_choice in ("n", "no"):
            print("Graph generation skipped.")
            break

        else:
            print("Invalid choice. Please enter y or n.")

    while True:
        report_choice = input(
            "\nGenerate engineering PDF report? (y/n): "
        ).strip().lower()

        if report_choice in ("y", "yes"):
            from report import generate_report

            report_material = (
                "Custom Material" if selection == "3" else material_name
            )

            pdf_path = generate_report(
                material_name=report_material,
                force_n=force,
                area_mm2=area,
                yield_strength_mpa=yield_strength,
            )

            print(f"PDF report saved to: {pdf_path}")
            break

        elif report_choice in ("n", "no"):
            print("PDF report skipped.")
            break

        else:
            print("Invalid choice. Please enter y or n.")
            

