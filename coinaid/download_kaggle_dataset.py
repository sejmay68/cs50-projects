import os
# Source of this dataset: https://www.kaggle.com/datasets/sergiosaharovskiy/uscoins


# Set the Kaggle dataset ID
dataset_id = "sergiosaharovskiy/uscoins"  # Replace with the actual dataset ID from Kaggle

# Set the output directory
output_dir = "./us_coins_dataset"
os.makedirs(output_dir, exist_ok=True)

# Download the dataset
try:
    print("Downloading dataset...")
    os.system(f"kaggle datasets download -d {dataset_id} -p {output_dir} --unzip")
    print(f"Dataset downloaded and extracted to: {output_dir}")
except Exception as e:
    print(f"Error: {e}")
char*()
