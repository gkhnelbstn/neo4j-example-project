# Neo4j Graph Database Python Project

This project is designed to practice graph data modeling and querying using the Neo4j graph database with Python, following OOP principles.

## Purpose
- Learn to set up Neo4j on Cloud and Docker environments
- Transform data from Kaggle into a graph model
- Load and query data in Neo4j using Python OOP

## Dataset Used
- [MovieLens](https://www.kaggle.com/datasets/grouplens/movielens-20m-dataset)

## Folder Structure
- `src/` : Python source code (OOP modules)
- `data/raw/` : Raw data downloaded from Kaggle
- `data/processed/` : Processed data
- `data/enriched/` : Enriched data
- `notebooks/` : Jupyter notebooks for analysis
- `tests/` : Tests
- `docker/` : Docker-related files
- `config/` : Environment settings (cloud, local)
- `docs/` : Project documentation

## Setup
1. Install dependencies: `uv pip install -r requirements.txt` or `uv pip install -r pyproject.toml`
2. Download the MovieLens dataset into the `data/raw/` folder.
3. Add your Neo4j Cloud connection details to the .env files (`.env.dev`, `.env.test`, `.env.prod`).
4. Run the code or open the notebooks.

### Kaggle API Key
To download the Kaggle dataset, you need an API key. Generate an `API Token` from your [Kaggle account settings](https://www.kaggle.com/settings) and place the `kaggle.json` file in `~/.kaggle/kaggle.json`.

## License
MIT
