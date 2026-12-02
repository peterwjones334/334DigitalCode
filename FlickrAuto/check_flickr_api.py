import flickrapi
import argparse
import configparser

# Load configuration from a config file
config = configparser.ConfigParser()
config.read("D:\\MyRepo\\.git\\FlickrAuto\\flickr.ini")

API_KEY = config.get('Flickr' , 'api_key')
API_SECRET = config.get('Flickr' , 'secret')
# USER_ID = config.get('Flickr' , 'UserID')

# Authenticate with Flickr API
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')
flickr.authenticate_via_browser(perms='read')

def get_user_details():
    """Fetch and print the basic details of the authenticated user."""
    try:
        # Fetch the user NSID using the username
        username_input = config.get('Flickr', 'Username')  # Replace with your actual username
        response = flickr.people.findByUsername(username=username_input)
        USER_ID = response['user']['nsid']
        
        # Get user's information
        user_info = flickr.people.getInfo(user_id=USER_ID)['person']
        
        # Extract basic user details
        user_id = user_info['id']
        username = user_info['username']['_content']
        realname = user_info.get('realname', {}).get('_content', 'N/A')
        profile_url = f"https://www.flickr.com/people/{user_id}/"
        
        # Print user details
        print(f"User ID: {user_id}")
        print(f"Username: {username}")
        print(f"Real Name: {realname}")
        print(f"Profile URL: {profile_url}")
        
        # Return user details as a dictionary
        return {
            'user_id': user_id,
            'username': username,
            'realname': realname,
            'profile_url': profile_url
        }
        
    except flickrapi.exceptions.FlickrError as e:
        print(f"Flickr API Error: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

# Run the function to get user details
user_details = get_user_details()


