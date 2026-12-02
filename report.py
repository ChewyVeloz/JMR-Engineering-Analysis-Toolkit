
"""Generate PDF engineering analysis reports for JMR."""

from datetime import datetime
from pathlib import Path
import math

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

from main import calculate_stress, calculate_factor_of_safety


def generate_report(material_name, force_n, area_mm2, yield_strength_mpa):
    """Generate an educational axial stress analysis PDF."""

    if not material_name.strip():
        raise ValueError("Material name is required.")

    values = (force_n, area_mm2, yield_strength_mpa)

    if not all(math.isfinite(value) for value in values):
        raise ValueError("All numeric values must be finite.")

    stress = calculate_stress(force_n, area_mm2)
    factor_of_safety = calculate_factor_of_safety(
        stress, yield_strength_mpa
    )
 
    report_folder = Path.home() / "Documents" / "JMR Engineering Analysis Toolkit" / "reports"
    report_folder.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report_path = report_folder / f"JMR_Analysis_{timestamp}.pdf"

    fig = plt.figure(figsize=(8.27, 11.69), facecolor="white")

    fig.text(
        0.08, 0.95, "JMR Applied Technologies LLC",
        fontsize=17, weight="bold"
    )
    fig.text(
        0.08, 0.92, "Mechanical Engineering Analysis Report",
        fontsize=13
    )

    fig.text(
        0.08, 0.87, "AXIAL STRESS ANALYSIS",
        fontsize=12, weight="bold"
    )

    loading = "Tension" if force_n > 0 else "Compression"

    details = [
        ("Date", datetime.now().strftime("%B %d, %Y")),
        ("Material", material_name),
        ("Loading", loading),
        ("Applied Force", f"{force_n:,.2f} N"),
        ("Cross-sectional Area", f"{area_mm2:,.2f} mm²"),
        ("Reference Yield Strength", f"{yield_strength_mpa:.2f} MPa"),
        ("Average Axial Stress", f"{stress:.2f} MPa"),
        ("Yield-based Factor of Safety", f"{factor_of_safety:.2f}"),
    ]

    for index, (label, value) in enumerate(details):
        fig.text(
            0.08, 0.83 - index * 0.035,
            f"{label}: {value}",
            fontsize=10
        )

    fig.text(
        0.08, 0.51, "STRESS VS. APPLIED FORCE",
        fontsize=12, weight="bold"
    )

    maximum_force = max(
        abs(force_n) * 1.2,
        area_mm2 * yield_strength_mpa * 1.15
    )

    forces = [
        maximum_force * index / 20
        for index in range(21)
    ]
    stresses = [force / area_mm2 for force in forces]

    ax = fig.add_axes((0.13, 0.20, 0.75, 0.27))

    ax.plot(forces, stresses, label="Axial Stress")
    ax.axhline(
        yield_strength_mpa, linestyle="--",
        label="Reference Yield Strength"
    )
    ax.scatter(
        [abs(force_n)], [abs(stress)],
        color="red", zorder=5, label="Analyzed Load"
    )

    ax.set_xlabel("Applied Force Magnitude (N)")
    ax.set_ylabel("Axial Stress Magnitude (MPa)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)

    fig.text(
        0.08, 0.12,
        "Equations: Stress = Force / Area; "
        "FoS = Yield Strength / |Stress|",
        fontsize=9
    )

    fig.text(
        0.08, 0.07,
        "Educational calculation only. Material properties must be "
        "verified.\n"
        "Does not assess buckling, fatigue, stress concentrations, "
        "or other failure modes.\n"
        "Not a certified structural safety assessment.",
        fontsize=8
    )

    with PdfPages(report_path) as pdf:
        pdf.savefig(fig)

    plt.close(fig)

    return report_path
