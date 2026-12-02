import flickrapi
import configparser
from pathlib import Path

# Load API credentials from config
config = configparser.ConfigParser()
config.read("D:\\MyRepo\\.git\\FlickrAuto\\flickr.ini")
API_KEY = config.get("Flickr", "api_key")
API_SECRET = config.get("Flickr", "secret")

# Initialize the Flickr API
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')

def authenticate():
    """Authenticate with Flickr and obtain a token."""
    if not flickr.token_valid(perms="delete"):
        flickr.get_request_token(oauth_callback="oob")
        authorize_url = flickr.auth_url(perms="delete")
        print(f"Go to this URL and authorize the app: {authorize_url}")
        verifier = input("Enter the verification code: ")
        flickr.get_access_token(verifier)

def upload_file(file_path, title=None, description=None, tags=None, is_public=0, is_friend=0, is_family=0):
    """Upload a photo to Flickr with specified metadata and permissions."""
    print(f"Uploading '{file_path}' to Flickr...")
    response = flickr.upload(
        filename=str(file_path),
        title=title or Path(file_path).stem,
        description=description or "Uploaded via script",
        tags=tags or "",
        is_public=str(is_public),
        is_friend=str(is_friend),
        is_family=str(is_family)
    )
    photo_id = response['photoid']['_content']
    print(f"Upload complete with photo ID: {photo_id}")
    return photo_id

def create_album(title, primary_photo_id, description=""):
    """Creates a new album (photoset) with the specified title and primary photo."""
    response = flickr.photosets.create(title=title, primary_photo_id=primary_photo_id, description=description)
    photoset_id = response['photoset']['id']
    print(f"Album '{title}' created with ID: {photoset_id}")
    return photoset_id

def add_photo_to_album(photoset_id, photo_id):
    """Adds a photo to an existing album (photoset)."""
    flickr.photosets.addPhoto(photoset_id=photoset_id, photo_id=photo_id)
    print(f"Photo ID {photo_id} added to album ID {photoset_id}")

def set_tags(photo_id, tags):
    """Sets tags for an existing photo."""
    flickr.photos.addTags(photo_id=photo_id, tags=" ".join(tags))
    print(f"Tags set for photo ID {photo_id}: {tags}")

def set_permissions(photo_id, is_public=0, is_friend=0, is_family=0):
    """Sets permissions for a photo."""
    flickr.photos.setPerms(photo_id=photo_id, is_public=str(is_public), is_friend=str(is_friend), is_family=str(is_family))
    print(f"Permissions set for photo ID {photo_id}")

def get_albums():
    """Retrieves all albums (photosets) for the authenticated user."""
    response = flickr.photosets.getList(user_id="me")
    albums = response["photosets"]["photoset"]
    for album in albums:
        print(f"Album ID: {album['id']}, Title: {album['title']['_content']}")
    return albums

def get_photos_in_album(photoset_id):
    """Retrieves all photos in a specified album (photoset)."""
    response = flickr.photosets.getPhotos(photoset_id=photoset_id)
    photos = response['photoset']['photo']
    for photo in photos:
        print(f"Photo ID: {photo['id']}, Title: {photo['title']}")
    return photos

def delete_photo(photo_id):
    """Deletes a photo from Flickr."""
    flickr.photos.delete(photo_id=photo_id)
    print(f"Photo ID {photo_id} has been deleted.")


# Upload a File:
photo_id = upload_file("path/to/photo.jpg", title="My Photo", description="A sample photo", tags="sample tag1 tag2")

# Create and Add to Album:
album_id = create_album("My Album", primary_photo_id=photo_id, description="Sample album description")
add_photo_to_album(album_id, photo_id)

# Set Tags and Permissions:
set_tags(photo_id, tags=["holiday", "summer", "beach"])
set_permissions(photo_id, is_public=1, is_friend=0, is_family=0)

# Retrieve and Manage Albums:
albums = get_albums()
for album in albums:
    print(f"Album Title: {album['title']['_content']}, ID: {album['id']}")

# Delete a Photo:
delete_photo(photo_id)

# Replace a Photo:
replace_photo("path/to/new_photo.jpg", photo_id)


