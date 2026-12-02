import tkinter as tk
from tkinter import messagebox
from utils.xml_utils import load_device_types, save_device_types
from utils.gui_utils import create_gui

# Load existing device types
device_types = load_device_types('config/device_types.xml')

# Create the main GUI
root = tk.Tk()
root.title("Device Types Configuration")

create_gui(root, device_types)

root.mainloop()
