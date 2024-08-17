import os
import subprocess

def convert_jpeg_to_jpegxl(folder_path):
    """
    Converts all JPEG images in the specified folder to JPEG XL format using the cjxl tool.
    
    :param folder_path: Path to the folder containing JPEG images.
    """
    # Create the output folder if it doesn't exist
    output_folder = os.path.join(folder_path, 'converted_images_jpegxl')
    os.makedirs(output_folder, exist_ok=True)

    # Iterate through all files in the folder
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.jpeg') or filename.lower().endswith('.jpg'):
            jpeg_path = os.path.join(folder_path, filename)

            # Create the new filename for JPEG XL
            new_filename = f"{os.path.splitext(filename)[0]}.jxl"
            output_path = os.path.join(output_folder, new_filename)

            # Use the cjxl tool to convert JPEG to JPEG XL
            command = ['cjxl', jpeg_path, output_path]
            subprocess.run(command, check=True)

            print(f"Converted {filename} to {new_filename}")

# Example usage:
folder_path = 'path_to_your_jpeg_folder'  # Replace with the path to your folder containing JPEG images
convert_jpeg_to_jpegxl(folder_path)


## You need to install libjxl, which provides tools for encoding and decoding JPEG XL images. You can install it using package managers or build it from source. For example, on Ubuntu, you can install it via: sudo apt install libjxl-tools. For other platforms, you may need to build libjxl from source.cjxl Tool: This is the command-line tool from libjxl that handles the conversion from JPEG to JPEG XL format. The cjxl tool supports various options, such as adjusting compression levels or encoding speed. You can modify the command list to include any additional options you may need (e.g., --quality=90 for higher quality).

