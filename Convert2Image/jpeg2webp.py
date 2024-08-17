import os
from PIL import Image

def convert_jpeg_to_webp(folder_path, output_format='lossy'):
    """
    Converts all JPEG images in the specified folder to WebP format (lossy or lossless).

    :param folder_path: Path to the folder containing JPEG images.
    :param output_format: The desired output format ('lossy' or 'lossless').
    """
    if output_format not in ['lossy', 'lossless']:
        raise ValueError("Output format must be either 'lossy' or 'lossless'")

    # Create the output folder if it doesn't exist
    output_folder = os.path.join(folder_path, 'converted_images_webp')
    os.makedirs(output_folder, exist_ok=True)

    # Iterate through all files in the folder
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.jpeg') or filename.lower().endswith('.jpg'):
            jpeg_path = os.path.join(folder_path, filename)
            image = Image.open(jpeg_path)

            # Create the new filename for WebP
            new_filename = f"{os.path.splitext(filename)[0]}.webp"
            output_path = os.path.join(output_folder, new_filename)

            # Save the image as WebP with the appropriate compression setting
            if output_format == 'lossy':
                image.save(output_path, 'webp', quality=80)  # Default quality for lossy
            else:
                image.save(output_path, 'webp', lossless=True)

            print(f"Converted {filename} to {new_filename} with {output_format} compression.")

# Example usage:
folder_path = 'path_to_your_jpeg_folder'  # Replace with the path to your folder containing JPEG images
convert_jpeg_to_webp(folder_path, output_format='lossy')  # Choose 'lossy' or 'lossless'
