#!/usr/bin/env python3

import os
import time
import hashlib
import argparse
import configparser
import flickrapi
import sqlite3
from pathlib import Path
from datetime import datetime

# Load configuration from a config file
config = configparser.ConfigParser()
config.read("flickr.ini")

# Config values
FILES_DIR = config.get('Config', 'FILES_DIR')
DB_PATH = config.get('Config', 'DB_PATH')
API_KEY = config.get('Flickr', 'api_key')
API_SECRET = config.get('Flickr', 'secret')
SLEEP_TIME = config.getint('Config', 'SLEEP_TIME')
ALLOWED_EXTENSIONS = config.get('Config', 'ALLOWED_EXT').split(',')

# Initialize the Flickr API
flickr = flickrapi.FlickrAPI(API_KEY, API_SECRET, format='parsed-json')

# Database initialization
def setup_db():
    """Sets up the database if not already present."""
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_path TEXT UNIQUE,
                flickr_id TEXT,
                md5_checksum TEXT
            )
        """)
        conn.commit()

def md5_checksum(file_path):
    """Calculates MD5 checksum of a file."""
    with open(file_path, 'rb') as f:
        md5 = hashlib.md5()
        while chunk := f.read(8192):
            md5.update(chunk)
    return md5.hexdigest()

def authenticate():
    """Authenticate with Flickr and save token."""
    if not flickr.token_valid(perms='delete'):
        flickr.get_request_token(oauth_callback='oob')
        authorize_url = flickr.auth_url(perms='delete')
        print(f"Go to this URL and authorize the app: {authorize_url}")
        verifier = input("Enter the code: ")
        flickr.get_access_token(verifier)

def upload_file(file_path):
    """Uploads a single file to Flickr and logs it in the database."""
    checksum = md5_checksum(file_path)
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        # Check if file already exists in the DB with the same checksum
        cur.execute("SELECT flickr_id FROM files WHERE file_path = ? AND md5_checksum = ?", (file_path, checksum))
        if cur.fetchone():
            print(f"File '{file_path}' already uploaded. Skipping.")
            return

        print(f"Uploading '{file_path}' to Flickr...")
        try:
            response = flickr.upload(filename=file_path)
            flickr_id = response['photoid']['_content']
            cur.execute("INSERT OR REPLACE INTO files (file_path, flickr_id, md5_checksum) VALUES (?, ?, ?)",
                        (file_path, flickr_id, checksum))
            print(f"File '{file_path}' uploaded with Flickr ID: {flickr_id}")
        except Exception as e:
            print(f"Error uploading '{file_path}': {e}")

def upload_files_from_folder(folder_path):
    """Uploads all files in a folder to Flickr."""
    print(f"Starting upload for files in folder: {folder_path}")
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.split('.')[-1].lower() in ALLOWED_EXTENSIONS:
                upload_file(os.path.join(root, file))
    print("Upload complete.")

if __name__ == "__main__":
    # Argument parsing for CLI options
    parser = argparse.ArgumentParser(description="Upload files to Flickr.")
    parser.add_argument('--folder', type=str, default=FILES_DIR, help="Folder containing files to upload")
    parser.add_argument('--authenticate', action='store_true', help="Authenticate Flickr API")
    args = parser.parse_args()

    setup_db()
    if args.authenticate:
        authenticate()

    # Upload files from the specified folder
    upload_files_from_folder(args.folder)
    
    print("Script completed successfully.")
