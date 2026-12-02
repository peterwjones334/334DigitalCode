import tkinter as tk
from tkinter import messagebox
from utils.xml_utils import save_device_types

def create_gui(root, device_types):
    def add_or_update_device():
        type_name = entry_type.get()
        height_mm = entry_height_mm.get()
        width_mm = entry_width_mm.get()
        depth_mm = entry_depth_mm.get()
        mass_kg = entry_mass_kg.get()
        power_input_watts = entry_power_input_watts.get()
        heat_output_watts = entry_heat_output_watts.get()

        if not type_name or not height_mm or not width_mm or not depth_mm or not mass_kg or not power_input_watts or not heat_output_watts:
            messagebox.showerror("Error", "All fields must be filled out.")
            return

        device_types[type_name] = {
            'heightMM': height_mm,
            'widthMM': width_mm,
            'depthMM': depth_mm,
            'massKG': mass_kg,
            'powerInputWatts': power_input_watts,
            'heatOutputWatts': heat_output_watts
        }
        save_device_types('config/device_types.xml', device_types)
        messagebox.showinfo("Success", f"Device '{type_name}' added/updated successfully.")
        clear_form()

    def clear_form():
        entry_type.delete(0, tk.END)
        entry_height_mm.delete(0, tk.END)
        entry_width_mm.delete(0, tk.END)
        entry_depth_mm.delete(0, tk.END)
        entry_mass_kg.delete(0, tk.END)
        entry_power_input_watts.delete(0, tk.END)
        entry_heat_output_watts.delete(0, tk.END)

    tk.Label(root, text="Device Type:").grid(row=0, column=0, padx=10, pady=5)
    global entry_type, entry_height_mm, entry_width_mm, entry_depth_mm, entry_mass_kg, entry_power_input_watts, entry_heat_output_watts
    entry_type = tk.Entry(root)
    entry_type.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(root, text="Height (mm):").grid(row=1, column=0, padx=10, pady=5)
    entry_height_mm = tk.Entry(root)
    entry_height_mm.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(root, text="Width (mm):").grid(row=2, column=0, padx=10, pady=5)
    entry_width_mm = tk.Entry(root)
    entry_width_mm.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(root, text="Depth (mm):").grid(row=3, column=0, padx=10, pady=5)
    entry_depth_mm = tk.Entry(root)
    entry_depth_mm.grid(row=3, column=1, padx=10, pady=5)

    tk.Label(root, text="Mass (kg):").grid(row=4, column=0, padx=10, pady=5)
    entry_mass_kg = tk.Entry(root)
    entry_mass_kg.grid(row=4, column=1, padx=10, pady=5)

    tk.Label(root, text="Power Input (Watts):").grid(row=5, column=0, padx=10, pady=5)
    entry_power_input_watts = tk.Entry(root)
    entry_power_input_watts.grid(row=5, column=1, padx=10, pady=5)

    tk.Label(root, text="Heat Output (Watts):").grid(row=6, column=0, padx=10, pady=5)
    entry_heat_output_watts = tk.Entry(root)
    entry_heat_output_watts.grid(row=6, column=1, padx=10, pady=5)

    tk.Button(root, text="Add/Update Device", command=add_or_update_device).grid(row=7, columnspan=2, pady=10)
