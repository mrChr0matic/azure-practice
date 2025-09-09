from azure.storage.blob import BlobServiceClient
import os
from dotenv import load_dotenv

load_dotenv()

conn_str = os.environ.get("AZURE_CONN_STR")
container_name = "newcontainer"
local_file = "image.png"
blob_name = os.path.basename(local_file)  

blob_service_client = BlobServiceClient.from_connection_string(conn_str)

container_client = blob_service_client.get_container_client(container_name)

try:
    container_client.create_container()
    print(f"Container '{container_name}' created.")
except Exception as e:
    print(f"Container '{container_name}' already exists or error: {e}")
    
blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)

with open(local_file, "rb") as f:
    blob_client.upload_blob(f, overwrite = True)
    print(f"File '{local_file}' uploaded to blob '{blob_name}' successfully.")