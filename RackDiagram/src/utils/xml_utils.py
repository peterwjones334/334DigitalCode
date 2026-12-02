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
