import pandas as pd
from typing import Tuple

def load_movielens_data(data_dir: str = "data/raw") -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Loads MovieLens data from the specified directory.
    Returns movies, users, and ratings as DataFrames.
    """
    movies = pd.read_csv(f"{data_dir}/movies.csv")
    ratings = pd.read_csv(f"{data_dir}/ratings.csv")
    users = ratings['userId'].drop_duplicates().to_frame()
    users.columns = ['userId']
    return movies, users, ratings
