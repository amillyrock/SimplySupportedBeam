import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt


# -----------------------------
# Beam Calculations
# -----------------------------
def calculate_shear_moment(L, P, a):
    """
    Simply supported beam with one point load.
    L = span
    P = load magnitude
    a = distance from left support
    """

    # Reactions
    R1 = P * (L - a) / L
    R2 = P * a / L

    # Shear and moment distribution
    x = np.linspace(0, L, 60)

    V = np.piecewise(
        x,
        [x < a, x >= a],
        [lambda x: R1,
         lambda x: R1 - P]
    )

    M = np.piecewise(
        x,
        [x < a, x >= a],
        [lambda x: R1 * x,
         lambda x: R1 * x - P * (x - a)]
    )

    return x, V, M, R1, R2


# -----------------------------
# GUI
# -----------------------------
def run_calculation():
    try:
        L = float(span_entry.get())
        P = float(load_entry.get())
        a = float(location_entry.get())

        if a < 0 or a > L:
            messagebox.showerror("Error", "Load location must be within the beam length.")
            return

        x, V, M, R1, R2 = calculate_shear_moment(L, P, a)

        messagebox.showinfo("Reactions",
                            f"Left Reaction R1 = {R1:.2f}\n"
                            f"Right Reaction R2 = {R2:.2f}")

        # Plot shear
        plt.figure(figsize=(8, 4))
        plt.plot(x, V)
        plt.axhline(0, color="black", linewidth=0.8)
        plt.title("Shear Diagram")
        plt.xlabel("Position (ft)")
        plt.ylabel("Shear (k)")
        plt.grid(True)
        plt.show()

        # Plot moment
        plt.figure(figsize=(8, 4))
        plt.plot(x, M)
        plt.axhline(0, color="black", linewidth=0.8)
        plt.title("Moment Diagram")
        plt.xlabel("Position (ft)")
        plt.ylabel("Moment (ft-k)")
        plt.grid(True)
        plt.show()

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values.")


# -----------------------------
# Window Setup
# -----------------------------
root = tk.Tk()
root.title("Beam Shear & Moment Calculator")
root.geometry("350x250")

title_label = ttk.Label(root, text="Simply Supported Beam", font=("Arial", 14))
title_label.pack(pady=10)

main_frame = ttk.Frame(root)
main_frame.pack(pady=10)

ttk.Label(main_frame, text="Span Length (ft):").grid(row=0, column=0, sticky="w", pady=5)
span_entry = ttk.Entry(main_frame)
span_entry.grid(row=0, column=1)

ttk.Label(main_frame, text="Load P (kips):").grid(row=1, column=0, sticky="w", pady=5)
load_entry = ttk.Entry(main_frame)
load_entry.grid(row=1, column=1)

ttk.Label(main_frame, text="Load Location a (ft):").grid(row=2, column=0, sticky="w", pady=5)
location_entry = ttk.Entry(main_frame)
location_entry.grid(row=2, column=1)

calc_button = ttk.Button(root, text="Calculate", command=run_calculation)
calc_button.pack(pady=15)

root.mainloop()
