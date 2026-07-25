import urllib.request
import os

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
output_path = "titanic.csv"

print(f"Downloading Titanic dataset from {url}...")
urllib.request.urlretrieve(url, output_path)
print(f"Dataset downloaded successfully to {output_path} ({os.path.getsize(output_path)} bytes).")
