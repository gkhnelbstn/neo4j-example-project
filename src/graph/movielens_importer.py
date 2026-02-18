from .neo4j_connector import Neo4jConnector
from .movielens_model import Movie, User, Rating
from src.data.movielens_loader import load_movielens_data

def import_movielens_to_neo4j(connector: Neo4jConnector, data_dir: str = "data/raw"):
    """
    Imports MovieLens data into Neo4j.
    Creates Movie and User nodes, and RATED relationships.
    """
    movies, users, ratings = load_movielens_data(data_dir)
    # Add Movie nodes
    for _, row in movies.iterrows():
        movie = Movie(row['movieId'], {"title": row['title'], "genres": row['genres']})
        connector.execute_query(
            """
            MERGE (m:Movie {movieId: $movieId})
            SET m.title = $title, m.genres = $genres
            """,
            {"movieId": movie.id, "title": movie.properties["title"], "genres": movie.properties["genres"]}
        )
    # Add User nodes
    for _, row in users.iterrows():
        user = User(row['userId'], {})
        connector.execute_query(
            """
            MERGE (u:User {userId: $userId})
            """,
            {"userId": user.id}
        )
    # Add Rating relationships
    for _, row in ratings.iterrows():
        rating = Rating(User(row['userId'], {}), Movie(row['movieId'], {}), "RATED", {"rating": row['rating'], "timestamp": row['timestamp']})
        connector.execute_query(
            """
            MATCH (u:User {userId: $userId}), (m:Movie {movieId: $movieId})
            MERGE (u)-[r:RATED]->(m)
            SET r.rating = $rating, r.timestamp = $timestamp
            """,
            {"userId": rating.start_node.id, "movieId": rating.end_node.id, "rating": rating.properties["rating"], "timestamp": rating.properties["timestamp"]}
        )
