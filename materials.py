
"""Reference materials for educational engineering calculations."""

MATERIALS = {
    "A36 Steel": {
        "yield_strength_mpa": 250,
        "elastic_modulus_gpa": 200,
        "density_kg_m3": 7850,
        "note": "Reference values; verify thickness and product specification."
    },
    "Aluminum 6061-T6": {
        "yield_strength_mpa": 276,
        "elastic_modulus_gpa": 68.9,
        "density_kg_m3": 2700,
        "note": "Typical values; not guaranteed design minimums."
    }
}


def get_material(name):
    """Retrieve reference properties for a selected material."""
    if name not in MATERIALS:
        raise ValueError(f"Unknown material: {name}")

    return MATERIALS[name].copy()
