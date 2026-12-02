import flickrapi
import csv
import argparse
import configparser

# Load configuration from a config file
config = configparser.ConfigParser()
config.read("D:\\MyRepo\\.git\\FlickrAuto\\flickr.ini")
API_KEY = config.get('Flickr', 'api_key')
API_SECRET = config.get('Flickr', 'secret')
filename = config.get('Config','CSVPATH')

# Authenticate with Flickr API
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')
flickr.authenticate_via_browser(perms='read')

def list_user_albums():
    """Retrieve all albums and their basic information."""
    albums = flickr.photosets.getList()
    album_data = []
    
    for album in albums['photosets']['photoset']:
        album_id = album['id']
        album_title = album['title']['_content']
        album_description = album['description']['_content']
        album_num_photos = album['photos']
        album_created = album['date_create']
        album_updated = album['date_update']
        owner_id = album['owner']
        album_url = f"https://www.flickr.com/photos/{owner_id}/albums/{album_id}"
        
        album_data.append({
            'album_id': album_id,
            'album_title': album_title,
            'album_description': album_description,
            'number_of_photos': album_num_photos,
            'date_created': album_created,
            'date_updated': album_updated,
            'album_url': album_url
        })
    
    return album_data

def save_to_csv(data, filename):
    """Save album metadata to a CSV file."""
    keys = data[0].keys()  # Get column headers from the first row of data
    with open(filename, 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(data)
    print(f"Data saved to {filename}")

# Main process
album_data = list_user_albums()
save_to_csv(album_data, filename)
