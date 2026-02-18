from .base import Node, Relationship
from typing import Dict, Any

class Movie(Node):
    def to_dict(self) -> Dict[str, Any]:
        """
        Returns a dictionary representation of the Movie node.
        """
        return {"id": self.id, **self.properties}

class User(Node):
    def to_dict(self) -> Dict[str, Any]:
        """
        Returns a dictionary representation of the User node.
        """
        return {"id": self.id, **self.properties}

class Rating(Relationship):
    def to_dict(self) -> Dict[str, Any]:
        """
        Returns a dictionary representation of the Rating relationship.
        """
        return {
            "start_node": self.start_node.id,
            "end_node": self.end_node.id,
            "rel_type": self.rel_type,
            **self.properties
        }
