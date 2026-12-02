import xml.etree.ElementTree as ET

def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()
    devices = []
    for device in root.findall('device'):
        device_info = {
            'name': device.find('name').text,
            'type': device.find('type').text,
            'height_mm': int(device.find('size/heightMM').text),
            'width_mm': int(device.find('size/widthMM').text),
            'depth_mm': int(device.find('size/depthMM').text),
            'u_size': int(device.find('uSize').text),
            'position_u': int(device.find('positionU').text),
            'mass_kg': float(device.find('massKG').text),
            'power_input_watts': int(device.find('powerInputWatts').text),
            'heat_output_watts': int(device.find('heatOutputWatts').text),
            'additional_info': device.find('additionalInfo').text
        }
        devices.append(device_info)
    return devices

def generate_markdown(devices):
    markdown = ""
    total_devices = len(devices)
    total_mass = sum(device['mass_kg'] for device in devices)
    total_u_size = sum(device['u_size'] for device in devices)
    total_power = sum(device['power_input_watts'] for device in devices)
    total_heat = sum(device['heat_output_watts'] for device in devices)

    # Adding summary table
    markdown += "## Summary\n\n"
    markdown += "| Attribute            | Total                |\n"
    markdown += "|----------------------|----------------------|\n"
    markdown += f"| Number of Devices    | {total_devices}      |\n"
    markdown += f"| Total Mass (kg)      | {total_mass}         |\n"
    markdown += f"| Total U Size         | {total_u_size}       |\n"
    markdown += f"| Total Power (Watts)  | {total_power}       |\n"
    markdown += f"| Total Heat (Watts)   | {total_heat}        |\n\n"

    # Adding detailed device information
    for device in devices:
        markdown += f"## {device['name']} ({device['type']})\n\n"
        markdown += "| Attribute           | Value                |\n"
        markdown += "|---------------------|----------------------|\n"
        markdown += f"| Name                | {device['name']}     |\n"
        markdown += f"| Type                | {device['type']}     |\n"
        markdown += f"| Height (mm)         | {device['height_mm']} |\n"
        markdown += f"| Width (mm)          | {device['width_mm']}  |\n"
        markdown += f"| Depth (mm)          | {device['depth_mm']}  |\n"
        markdown += f"| U Size              | {device['u_size']}    |\n"
        markdown += f"| Position (U)        | {device['position_u']} |\n"
        markdown += f"| Mass (kg)           | {device['mass_kg']}   |\n"
        markdown += f"| Power Input (Watts) | {device['power_input_watts']} |\n"
        markdown += f"| Heat Output (Watts) | {device['heat_output_watts']} |\n"
        markdown += f"| Additional Info     | {device['additional_info']} |\n\n"
    
    return markdown

def save_markdown(file_path, content):
    with open(file_path, 'w') as file:
        file.write(content)

# Main execution
xml_file_path = 'd:\\process\\project78\\rack_configuration.xml'
markdown_file_path = 'd:\\process\\project78\\rack_configuration2.md'

devices = parse_xml(xml_file_path)
markdown_content = generate_markdown(devices)
save_markdown(markdown_file_path, markdown_content)

print(f"Markdown file '{markdown_file_path}' generated successfully.")



