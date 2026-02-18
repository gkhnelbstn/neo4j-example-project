import os
import kaggle

# To use the Kaggle API, you must have a kaggle.json API key file in ~/.kaggle/kaggle.json
# See: https://www.kaggle.com/docs/api

def download_movielens(destination_folder: str = "data/raw"):
    os.makedirs(destination_folder, exist_ok=True)
    kaggle.api.authenticate()
    kaggle.api.dataset_download_files('grouplens/movielens-20m-dataset',
                                      path=destination_folder, unzip=True)

if __name__ == "__main__":
    download_movielens()
