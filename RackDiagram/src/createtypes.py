import tkinter as tk
from tkinter import ttk, messagebox
import xml.etree.ElementTree as ET

def load_device_types(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()
    device_types = {}
    for device_type in root.findall('deviceType'):
        type_name = device_type.find('type').text
        device_types[type_name] = {
            'heightMM': device_type.find('heightMM').text,
            'widthMM': device_type.find('widthMM').text,
            'depthMM': device_type.find('depthMM').text,
            'massKG': device_type.find('massKG').text,
            'powerInputWatts': device_type.find('powerInputWatts').text,
            'heatOutputWatts': device_type.find('heatOutputWatts').text
        }
    return device_types

def save_device_types(file_path, device_types):
    root = ET.Element('deviceTypes')
    for type_name, attributes in device_types.items():
        device_type = ET.SubElement(root, 'deviceType')
        ET.SubElement(device_type, 'type').text = type_name
        ET.SubElement(device_type, 'heightMM').text = attributes['heightMM']
        ET.SubElement(device_type, 'widthMM').text = attributes['widthMM']
        ET.SubElement(device_type, 'depthMM').text = attributes['depthMM']
        ET.SubElement(device_type, 'massKG').text = attributes['massKG']
        ET.SubElement(device_type, 'powerInputWatts').text = attributes['powerInputWatts']
        ET.SubElement(device_type, 'heatOutputWatts').text = attributes['heatOutputWatts']
    tree = ET.ElementTree(root)
    tree.write(file_path)

def add_or_update_device(device_types):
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
    save_device_types('device_types.xml', device_types)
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

# Load existing device types
device_types = load_device_types('d://process//project78//device_types.xml')

# Create GUI form
root = tk.Tk()
root.title("Device Types Configuration")

tk.Label(root, text="Device Type:").grid(row=0, column=0, padx=10, pady=5)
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

tk.Button(root, text="Add/Update Device", command=lambda: add_or_update_device(device_types)).grid(row=7, columnspan=2, pady=10)

root.mainloop()
