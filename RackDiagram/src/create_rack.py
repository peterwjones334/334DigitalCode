import tkinter as tk
from tkinter import ttk, messagebox
import xml.etree.ElementTree as ET

# Function to load device types from XML configuration file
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

# Function to update rack configuration XML with new device
def update_rack_configuration(xml_file, device_info):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    new_device = ET.SubElement(root, 'device')
    ET.SubElement(new_device, 'name').text = device_info['name']
    ET.SubElement(new_device, 'type').text = device_info['type']
    size = ET.SubElement(new_device, 'size')
    ET.SubElement(size, 'heightMM').text = device_info['heightMM']
    ET.SubElement(size, 'widthMM').text = device_info['widthMM']
    ET.SubElement(size, 'depthMM').text = device_info['depthMM']
    ET.SubElement(new_device, 'uSize').text = device_info['uSize']
    ET.SubElement(new_device, 'positionU').text = device_info['positionU']
    ET.SubElement(new_device, 'massKG').text = device_info['massKG']
    ET.SubElement(new_device, 'powerInputWatts').text = device_info['powerInputWatts']
    ET.SubElement(new_device, 'heatOutputWatts').text = device_info['heatOutputWatts']
    ET.SubElement(new_device, 'additionalInfo').text = device_info.get('additionalInfo', '')

    tree.write(xml_file)

# Function to handle form submission
def submit_form():
    name = entry_name.get()
    device_type = combo_type.get()
    position_u = entry_position_u.get()

    if not name or not device_type or not position_u:
        messagebox.showerror("Error", "All fields must be filled out.")
        return

    if device_type not in device_types:
        messagebox.showerror("Error", "Invalid device type selected.")
        return

    device_info = {
        'name': name,
        'type': device_type,
        'heightMM': device_types[device_type]['heightMM'],
        'widthMM': device_types[device_type]['widthMM'],
        'depthMM': device_types[device_type]['depthMM'],
        'uSize': str(int(device_types[device_type]['heightMM']) // 44),  # Assuming 1U = 44mm
        'positionU': position_u,
        'massKG': device_types[device_type]['massKG'],
        'powerInputWatts': device_types[device_type]['powerInputWatts'],
        'heatOutputWatts': device_types[device_type]['heatOutputWatts']
    }

    update_rack_configuration('d://process//project78//rack_configuration.xml', device_info)
    messagebox.showinfo("Success", "Device added successfully.")

# Load device types
device_types = load_device_types('d://process//project78//device_types.xml')

# Create GUI form
root = tk.Tk()
root.title("Rack Configuration Input Form")

tk.Label(root, text="Device Name:").grid(row=0, column=0, padx=10, pady=5)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Device Type:").grid(row=1, column=0, padx=10, pady=5)
combo_type = ttk.Combobox(root, values=list(device_types.keys()))
combo_type.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Position (U):").grid(row=2, column=0, padx=10, pady=5)
entry_position_u = tk.Entry(root)
entry_position_u.grid(row=2, column=1, padx=10, pady=5)

tk.Button(root, text="Submit", command=submit_form).grid(row=3, columnspan=2, pady=10)

root.mainloop()
