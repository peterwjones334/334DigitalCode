import flickrapi
from concurrent.futures import ThreadPoolExecutor, as_completed
import configparser

# Load configuration from a config file
config = configparser.ConfigParser()

config.read("flickr.ini")
API_KEY = config.get('Flickr', 'api_key')
API_SECRET = config.get('Flickr', 'secret')

# Authenticate with Flickr API
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')
flickr.authenticate_via_browser(perms='write')

def get_album_photos(album_id):
    """Fetch all photo IDs in a specific album."""
    photos = flickr.photosets.getPhotos(photoset_id=album_id)
    return [photo['id'] for photo in photos['photoset']['photo']]

def update_photo_metadata(photo_id, tags, is_public, is_friend, is_family, safety_level):
    """Update tags, permissions, and safety level for a photo."""
    try:
        # Set tags
        flickr.photos.setTags(photo_id=photo_id, tags=tags)
        
        # Set permissions
        flickr.photos.setPerms(
            photo_id=photo_id,
            is_public=is_public,
            is_friend=is_friend,
            is_family=is_family
        )
        
        # Set safety level
        flickr.photos.setSafetyLevel(photo_id=photo_id, safety_level=safety_level)
        print(f"Successfully updated photo {photo_id}")
    except Exception as e:
        print(f"Error updating photo {photo_id}: {e}")

def update_album_photos_metadata_parallel(album_id, tags, is_public=0, is_friend=0, is_family=0, safety_level=1, max_workers=5):
    """Update metadata for all photos in a specified album in parallel."""
    # Get all photos in the album
    photo_ids = get_album_photos(album_id)
    print(f"Updating {len(photo_ids)} photos in album {album_id}")
    
    # Use ThreadPoolExecutor for parallel processing
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all photo updates as separate tasks
        futures = [
            executor.submit(
                update_photo_metadata,
                photo_id,
                tags,
                is_public,
                is_friend,
                is_family,
                safety_level
            )
            for photo_id in photo_ids
        ]
        
        # Process completed tasks
        for future in as_completed(futures):
            try:
                future.result()  # This will re-raise any exceptions caught during execution
            except Exception as e:
                print(f"Error in processing photo update: {e}")

# Input your album ID here
album_id = 'YOUR_ALBUM_ID'
tags = "your_tag1 your_tag2"  # Replace with the tags you want to apply

# Example permissions and safety level
is_public = 0  # 0 = private, 1 = public
is_friend = 1  # 1 = visible to friends
is_family = 1  # 1 = visible to family
safety_level = 1  # 1 = safe, 2 = moderate, 3 = restricted

# Update all photos in the specified album in parallel
update_album_photos_metadata_parallel(album_id, tags, is_public, is_friend, is_family, safety_level)
