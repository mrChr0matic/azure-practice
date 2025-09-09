from azure.storage.blob import BlobServiceClient, BlobClient
import os
from dotenv import load_dotenv

load_dotenv()

conn_str = os.environ.get("AZURE_CONN_STR")
container_name = "images"
local_file = "image.png"
blob_name = os.path.basename(local_file)  

blob = BlobClient.from_connection_string(conn_str, container_name, blob_name)

with open("downloaded.png", "wb") as my_blob:
    blob_data = blob.download_blob()
    blob_data.readinto(my_blob)