import requests
import os

url = 'http://127.0.0.1:8000/api/upload/'

# CHANGE THIS to a real image path on your computer!
# The 'r' before the string helps Windows read the backslashes correctly.
image_path = r"C:\Users\harsh\Pictures\atsu-ghost-of-yotei-5120x2880-19073.jpg"

if not os.path.exists(image_path):
    print(f"ERROR: No image found at {image_path}. Please check the path!")
else:
    with open(image_path, 'rb') as img:
        files = {'image': img}
        print("Uploading image to Django...")
        response = requests.post(url, files=files)

    print("\n--- Server Response ---")
    print(f"Status Code: {response.status_code}")
    print(f"Data: {response.json()}")