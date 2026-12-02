import xml.etree.ElementTree as ET

def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()
    devices = []
    for device in root.findall('device'):
        device_info = {
            'name': device.find('name').text,
            'type': device.find('type').text,
            'height_mm': device.find('size/heightMM').text,
            'width_mm': device.find('size/widthMM').text,
            'depth_mm': device.find('size/depthMM').text,
            'u_size': device.find('uSize').text,
            'position_u': device.find('positionU').text,
            'mass_kg': device.find('massKG').text,
            'power_input_watts': device.find('powerInputWatts').text,
            'heat_output_watts': device.find('heatOutputWatts').text,
            'additional_info': device.find('additionalInfo').text
        }
        devices.append(device_info)
    return devices

def generate_markdown(devices):
    markdown = ""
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
markdown_file_path = 'd:\\process\\project78\\rack_configuration1.md'

devices = parse_xml(xml_file_path)
markdown_content = generate_markdown(devices)
save_markdown(markdown_file_path, markdown_content)

print(f"Markdown file '{markdown_file_path}' generated successfully.")
