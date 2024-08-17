import os
import uuid
from PIL import Image

def convert_webp_to_png_or_jpeg(folder_path, output_format='png'):
    """
    Converts all WebP images in the specified folder to PNG or JPEG format and renames them to a UID.

    :param folder_path: Path to the folder containing WebP images.
    :param output_format: The desired output format ('png' or 'jpeg').
    """
    if output_format not in ['png', 'jpeg']:
        raise ValueError("Output format must be either 'png' or 'jpeg'")

    # Create the output folder if it doesn't exist
    output_folder = os.path.join(folder_path, 'converted_images')
    os.makedirs(output_folder, exist_ok=True)

    # Iterate through all files in the folder
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.webp'):
            webp_path = os.path.join(folder_path, filename)
            image = Image.open(webp_path)

            # Generate a unique identifier for the new file name
            uid = str(uuid.uuid4())
            new_filename = f"{uid}.{output_format}"

            # Save the image in the new format
            output_path = os.path.join(output_folder, new_filename)
            image.save(output_path, format=output_format.upper())

            print(f"Converted {filename} to {new_filename}")

# Example usage:
folder_path = 'path_to_your_webp_folder'  # Replace with the path to your folder containing WebP images
convert_webp_to_png_or_jpeg(folder_path, output_format='png')
