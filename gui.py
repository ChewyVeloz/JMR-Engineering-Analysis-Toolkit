
import math
import tkinter as tk
from tkinter import ttk, messagebox

from main import calculate_stress, calculate_factor_of_safety
from materials import get_material


# Create the main application window
root = tk.Tk()
root.title("JMR Engineering Analysis Toolkit")
root.geometry("700x650")

frame = ttk.Frame(root, padding=25)
frame.pack(fill="both", expand=True)
frame.columnconfigure(1, weight=1)

ttk.Label(
    frame,
    text="JMR Engineering Analysis Toolkit",
    font=("Segoe UI", 18, "bold")
).grid(row=0, column=0, columnspan=2, pady=20)

force_var = tk.StringVar(value="15000")
area_var = tk.StringVar(value="300")
material_var = tk.StringVar(value="A36 Steel")
yield_var = tk.StringVar(value="250")
result_var = tk.StringVar(value="Results will appear here.")


# Input fields
ttk.Label(frame, text="Applied Force (N):").grid(
    row=1, column=0, sticky="w", pady=10
)
ttk.Entry(frame, textvariable=force_var).grid(
    row=1, column=1, sticky="ew", pady=10
)

ttk.Label(frame, text="Cross-sectional Area (mm²):").grid(
    row=2, column=0, sticky="w", pady=10
)
ttk.Entry(frame, textvariable=area_var).grid(
    row=2, column=1, sticky="ew", pady=10
)

ttk.Label(frame, text="Material:").grid(
    row=3, column=0, sticky="w", pady=10
)
material_box = ttk.Combobox(
    frame,
    textvariable=material_var,
    values=["A36 Steel", "Aluminum 6061-T6", "Custom Material"],
    state="readonly"
)
material_box.grid(row=3, column=1, sticky="ew", pady=10)

ttk.Label(frame, text="Yield Strength (MPa):").grid(
    row=4, column=0, sticky="w", pady=10
)
yield_entry = ttk.Entry(
    frame, textvariable=yield_var, state="readonly"
)
yield_entry.grid(row=4, column=1, sticky="ew", pady=10)


# Update material properties
def update_material(event=None):
    if material_var.get() == "Custom Material":
        yield_entry.config(state="normal")
        yield_var.set("")
    else:
        material = get_material(material_var.get())
        yield_var.set(str(material["yield_strength_mpa"]))
        yield_entry.config(state="readonly")


material_box.bind("<<ComboboxSelected>>", update_material)


# Engineering calculation
def calculate():
    try:
        force = float(force_var.get())
        area = float(area_var.get())
        yield_strength = float(yield_var.get())

        if not all(math.isfinite(x) for x in
                   (force, area, yield_strength)):
            raise ValueError("Enter finite numbers only.")

        if force == 0:
            raise ValueError("Applied force must be nonzero.")
        if area <= 0:
            raise ValueError("Area must be positive.")
        if yield_strength <= 0:
            raise ValueError("Yield strength must be positive.")

        stress = calculate_stress(force, area)
        safety = calculate_factor_of_safety(
            stress, yield_strength
        )

        result_var.set(
            f"Average Axial Stress: {stress:.2f} MPa\n"
            f"Factor of Safety: {safety:.2f}"
        )

    except ValueError as error:
        messagebox.showerror("Invalid Input", str(error))


ttk.Button(
    frame,
    text="Calculate Engineering Results",
    command=calculate
).grid(row=5, column=0, columnspan=2, pady=25)

ttk.Label(
    frame,
    textvariable=result_var,
    font=("Segoe UI", 12),
    justify="center"
).grid(row=6, column=0, columnspan=2, pady=15)


# Generate engineering stress graph
def show_graph():
    try:
        area = float(area_var.get())
        yield_strength = float(yield_var.get())

        if not math.isfinite(area) or not math.isfinite(yield_strength):
            raise ValueError("Enter finite numbers only.")

        if area <= 0 or yield_strength <= 0:
            raise ValueError("Area and yield strength must be positive.")

        from visualization import plot_stress_vs_force

        plot_stress_vs_force(
            area_mm2=area,
            material_name=material_var.get(),
            yield_strength_mpa=yield_strength
        )

    except ValueError as error:
        messagebox.showerror("Graph Error", str(error))


ttk.Button(
    frame,
    text="Generate Stress Graph",
    command=show_graph
).grid(row=7, column=0, columnspan=2, pady=10)


# Generate engineering PDF report
def create_pdf_report():
    try:
        force = float(force_var.get())
        area = float(area_var.get())
        yield_strength = float(yield_var.get())

        if not all(math.isfinite(value) for value in
                   (force, area, yield_strength)):
            raise ValueError("Enter finite numbers only.")

        if force == 0 or area <= 0 or yield_strength <= 0:
            raise ValueError(
                "Force must be nonzero; area and yield strength "
                "must be positive."
            )

        from report import generate_report

        pdf_path = generate_report(
            material_name=material_var.get(),
            force_n=force,
            area_mm2=area,
            yield_strength_mpa=yield_strength
        )

        messagebox.showinfo(
            "PDF Report Created",
            f"Report saved to:\n{pdf_path}"
        )

    except (ValueError, OSError) as error:
        messagebox.showerror("PDF Report Error", str(error))


# Generate PDF Report button
ttk.Button(
    frame,
    text="Generate PDF Report",
    command=create_pdf_report
).grid(row=8, column=0, columnspan=2, pady=10)


# Reset the engineering calculator
def reset_form():
    force_var.set("15000")
    area_var.set("300")
    material_var.set("A36 Steel")
    yield_var.set("250")
    result_var.set("Results will appear here.")


ttk.Button(
    frame,
    text="Reset Inputs",
    command=reset_form
).grid(row=9, column=0, columnspan=2, pady=10)

root.mainloop()