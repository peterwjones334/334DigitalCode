import flickrapi
import csv
import time
import configparser

# Load configuration from a config file
config = configparser.ConfigParser()
config.read("flickr.ini")

API_KEY = config.get('Flickr', 'api_key')
API_SECRET = config.get('Flickr', 'secret')
# USER_ID = config.get('Flickr', 'UserID')

# Authenticate with Flickr API
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')
flickr.authenticate_via_browser(perms='read')

def get_album_photos(album_id):
    """Fetch all photo IDs in a specific album."""
    photos = flickr.photosets.getPhotos(photoset_id=album_id)
    return [photo['id'] for photo in photos['photoset']['photo']]

def get_photo_details(photo_id):
    """Retrieve tags, permissions, and safety level for a photo."""
    info = flickr.photos.getInfo(photo_id=photo_id)['photo']
    tags = [tag['_content'] for tag in info['tags']['tag']]
    safety_level = info['safety_level']
    
    permissions = {
        'is_public': info['visibility']['ispublic'],
        'is_friend': info['visibility']['isfriend'],
        'is_family': info['visibility']['isfamily']
    }
    
    return {
        'photo_id': photo_id,
        'title': info['title']['_content'],
        'tags': ', '.join(tags),
        'safety_level': safety_level,
        'permissions': permissions
    }

def list_user_albums():
    """Retrieve all albums and their photos, with metadata for each photo."""
    albums = flickr.photosets.getList()
    album_data = []
    
    for album in albums['photosets']['photoset']: 
        album_title = album['title']['_content']
        
        # Retrieve all photos in the album
        photo_ids = get_album_photos(album_id)
        
        for photo_id in photo_ids:
            photo_details = get_photo_details(photo_id)
            album_data.append({
                'album_id': album_id,
                'album_title': album_title,
                'photo_id': photo_details['photo_id'],
               # 'photo_title': photo_details['title'],
               # 'tags': photo_details['tags'],
               # 'safety_level': photo_details['safety_level'],
               # 'is_public': photo_details['permissions']['is_public'],
               # 'is_friend': photo_details['permissions']['is_friend'],
               # 'is_family': photo_details['permissions']['is_family']
            })
            # Pause to respect rate limits
            time.sleep(0.5)
    
    return album_data

def save_to_csv(data, filename='flickr_album_data.csv'):
    """Save album and photo metadata to a CSV file."""
    keys = data[0].keys()  # Get column headers from the first row of data
    with open(filename, 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(data)
    print(f"Data saved to {filename}")

# Main process
album_data = list_user_albums()
save_to_csv(album_data)
