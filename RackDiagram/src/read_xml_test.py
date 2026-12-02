import xml.etree.ElementTree as ET

xml_data = """
<rackConfiguration>
  <device>
    <name>Server1</name>
    <type>Server</type>
    <size>
      <heightMM>44</heightMM>
      <widthMM>482</widthMM>
      <depthMM>800</depthMM>
    </size>
    <uSize>1</uSize>
    <positionU>1</positionU>
    <massKG>12.5</massKG>
    <powerInputWatts>400</powerInputWatts>
    <heatOutputWatts>350</heatOutputWatts>
    <additionalInfo>Primary application server</additionalInfo>
  </device>
  <device>
    <name>Switch1</name>
    <type>Switch</type>
    <size>
      <heightMM>44</heightMM>
      <widthMM>482</widthMM>
      <depthMM>300</depthMM>
    </size>
    <uSize>1</uSize>
    <positionU>2</positionU>
    <massKG>3</massKG>
    <powerInputWatts>50</powerInputWatts>
    <heatOutputWatts>40</heatOutputWatts>
    <additionalInfo>24-port Gigabit Ethernet switch</additionalInfo>
  </device>
  <device>
    <name>UPS</name>
    <type>UPS</type>
    <size>
      <heightMM>132</heightMM>
      <widthMM>482</widthMM>
      <depthMM>600</depthMM>
    </size>
    <uSize>3</uSize>
    <positionU>3</positionU>
    <massKG>25</massKG>
    <powerInputWatts>600</powerInputWatts>
    <heatOutputWatts>500</heatOutputWatts>
    <additionalInfo>Uninterruptible power supply</additionalInfo>
  </device>
  <!-- Add more devices here -->
</rackConfiguration>
"""

# Parse XML
root = ET.fromstring(xml_data)

# Extract device information
for device in root.findall('device'):
    name = device.find('name').text
    device_type = device.find('type').text
    size = device.find('size')
    height_mm = size.find('heightMM').text
    width_mm = size.find('widthMM').text
    depth_mm = size.find('depthMM').text
    u_size = device.find('uSize').text
    position_u = device.find('positionU').text
    mass_kg = device.find('massKG').text
    power_input_watts = device.find('powerInputWatts').text
    heat_output_watts = device.find('heatOutputWatts').text
    additional_info = device.find('additionalInfo').text

    print(f"Device Name: {name}")
    print(f"Type: {device_type}")
    print(f"Size (HxWxD): {height_mm} x {width_mm} x {depth_mm} mm")
    print(f"U Size: {u_size}")
    print(f"Position (U): {position_u}")
    print(f"Mass: {mass_kg} kg")
    print(f"Power Input: {power_input_watts} Watts")
    print(f"Heat Output: {heat_output_watts} Watts")
    print(f"Additional Info: {additional_info}")
    print()
