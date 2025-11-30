import os
import requests
import zipfile

# --------------------------
# Fill these with YOUR credentials
# --------------------------
KAGGLE_USERNAME = "eaknath shinde"   # your Kaggle username
KAGGLE_KEY = "7a4583446afbe01b44a3e1590a845ec3"        # your API key

DATASET_OWNER = "sonalshinde123"
DATASET_NAME = "student-academic-performance-dataset"
WANTED_FILE = "Final_Marks_Data.csv"

OUTPUT_DIR = r"D:\Downloads\Kagglae_dataset_28-11-2025"
ZIP_PATH = os.path.join(OUTPUT_DIR, "dataset.zip")
FINAL_FILE_PATH = os.path.join(OUTPUT_DIR, WANTED_FILE)

# Download URL (entire dataset)
DOWNLOAD_URL = f"https://www.kaggle.com/api/v1/datasets/download/{DATASET_OWNER}/{DATASET_NAME}"

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("📡 Downloading dataset zip...")

response = requests.get(
    DOWNLOAD_URL,
    auth=(KAGGLE_USERNAME, KAGGLE_KEY),
    stream=True
)

if response.status_code != 200:
    print("❌ Download failed:", response.text)
    exit()

with open(ZIP_PATH, "wb") as f:
    for chunk in response.iter_content(chunk_size=1024):
        if chunk:
            f.write(chunk)

print("✅ Dataset ZIP downloaded:", ZIP_PATH)

# ------------------------------
# Extract only the needed file
# ------------------------------
print("📦 Extracting only:", WANTED_FILE)

with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
    if WANTED_FILE in zip_ref.namelist():
        zip_ref.extract(WANTED_FILE, OUTPUT_DIR)
        print("✅ File extracted:", FINAL_FILE_PATH)
    else:
        print("❌ File not found inside zip. Available files:")
        print(zip_ref.namelist())
