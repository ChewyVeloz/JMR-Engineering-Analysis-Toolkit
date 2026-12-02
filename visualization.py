
"""Engineering data visualization for JMR Analysis Toolkit."""

from pathlib import Path
import matplotlib.pyplot as plt

from main import calculate_stress
from materials import get_material


def plot_stress_vs_force(area_mm2=300, material_name="A36 Steel", yield_strength_mpa=None):
    """Plot axial stress versus applied tensile force."""

    if area_mm2 <= 0:
        raise ValueError("Cross-sectional area must be positive.")

    
    if yield_strength_mpa is None:
        material = get_material(material_name)
        yield_strength = material["yield_strength_mpa"]
    else:
        if yield_strength_mpa <= 0:
            raise ValueError("Yield strength must be positive.")
        yield_strength = yield_strength_mpa

    forces = list(range(0, 90001, 5000))

    stresses = [
        calculate_stress(force, area_mm2)
        for force in forces
    ]

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(
        forces,
        stresses,
        marker="o",
        label="Axial Stress"
    )

    ax.axhline(
        yield_strength,
        linestyle="--",
        label=f"{material_name} Reference Yield Strength"
    )

    ax.set_title("JMR Engineering - Axial Stress Analysis")
    ax.set_xlabel("Applied Force (N)")
    ax.set_ylabel("Axial Stress (MPa)")
    ax.grid(True)
    ax.legend()
  
    output_folder = Path.home() / "Documents" / "JMR Engineering Analysis Toolkit" / "plots"  
    output_folder.mkdir(parents=True, exist_ok=True)


    output_file = output_folder / "stress_vs_force.png"

    fig.savefig(output_file, dpi=150, bbox_inches="tight")

    print(f"Graph saved to: {output_file}")

    plt.show()
    plt.close(fig)


if __name__ == "__main__":
    plot_stress_vs_force()
