from neo4j import GraphDatabase
from typing import Any, Dict
import os
from dotenv import load_dotenv
from pathlib import Path

class Neo4jConnector:
    def __init__(self, uri: str, user: str, password: str, database: str = None, aura_instanceid: str = None, aura_instancename: str = None):
        self._driver = GraphDatabase.driver(uri, auth=(user, password))
        self.database = database
        self.aura_instanceid = aura_instanceid
        self.aura_instancename = aura_instancename

    def close(self):
        self._driver.close()

    def execute_query(self, query: str, parameters: Dict[str, Any] = None):
        with self._driver.session(database=self.database) as session:
            result = session.run(query, parameters or {})
            return [record for record in result]

    @staticmethod
    def from_env(env: str = None):
        """
        Loads environment variables from the appropriate .env file.
        If env is 'dev', 'test', or 'prod', loads .env.dev, .env.test, or .env.prod from project root.
        If env is None, tries .env, then .env.dev, then .env.prod in order.
        """
        project_root = Path(__file__).resolve().parent.parent.parent
        env_file = None
        if env:
            env_file = project_root / f".env.{env}"
            if not env_file.exists():
                raise FileNotFoundError(f"{env_file} does not exist!")
            load_dotenv(env_file, override=True)
        else:
            for candidate in [".env", ".env.dev", ".env.prod"]:
                env_path = project_root / candidate
                if env_path.exists():
                    load_dotenv(env_path, override=True)
                    break
        uri = os.getenv("NEO4J_URI")
        user = os.getenv("NEO4J_USERNAME") or os.getenv("NEO4J_USER")
        password = os.getenv("NEO4J_PASSWORD")
        database = os.getenv("NEO4J_DATABASE")
        aura_instanceid = os.getenv("AURA_INSTANCEID")
        aura_instancename = os.getenv("AURA_INSTANCENAME")
        if not all([uri, user, password]):
            raise ValueError("Neo4j connection information is missing! Check your .env or .env.dev file.")
        return Neo4jConnector(uri, user, password, database, aura_instanceid, aura_instancename)
