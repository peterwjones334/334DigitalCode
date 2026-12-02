import flickrapi
import configparser
import time

# Load API credentials from a config file
config = configparser.ConfigParser()
config.read("flickr.ini")
API_KEY = config.get("Flickr", "api_key")
API_SECRET = config.get("Flickr", "secret")

# Initialize the Flickr API with parsed JSON response format
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')

# Authenticate if necessary
def authenticate():
    """Authenticate with Flickr and obtain a token."""
    if not flickr.token_valid(perms="write"):
        flickr.get_request_token(oauth_callback="oob")
        authorize_url = flickr.auth_url(perms="write")
        print(f"Go to this URL and authorize the app: {authorize_url}")
        verifier = input("Enter the verification code: ")
        flickr.get_access_token(verifier)

# Function to get all photos in an album
def get_photos_in_album(photoset_id):
    """Retrieve all photos in a specified album (photoset)."""
    response = flickr.photosets.getPhotos(photoset_id=photoset_id)
    photos = response['photoset']['photo']
    return [photo['id'] for photo in photos]

# Function to set tags on a single photo
def set_tags_on_photo(photo_id, tags):
    """Sets tags on an individual photo."""
    tags = " ".join(tags)  # Flickr expects a space-separated string of tags
    try:
        flickr.photos.addTags(photo_id=photo_id, tags=tags)
        print(f"Tags set for photo ID {photo_id}: {tags}")
    except Exception as e:
        print(f"Error setting tags for photo ID {photo_id}: {e}")

# Function to apply tags to all photos in specified albums
def apply_tags_to_albums(album_ids, tags):
    """Apply consistent tags to all photos within specified albums."""
    for album_id in album_ids:
        print(f"Processing album ID {album_id}...")
        photo_ids = get_photos_in_album(album_id)
        for photo_id in photo_ids:
            set_tags_on_photo(photo_id, tags)
            time.sleep(0.5)  # Small delay to avoid rate limiting
        print(f"Tags applied to all photos in album ID {album_id}.")

# Define the albums (by ID) and tags you want to apply
album_ids = ["72157720000000001", "72157720000000002"]  # Replace with your album IDs
tags = ["my_tag1", "my_tag2", "consistent_tag"]  # Replace with your desired tags

# Authenticate and apply tags
authenticate()
apply_tags_to_albums(album_ids, tags)

print("Tagging complete.")
