from abc import ABC, abstractmethod
from typing import Dict, Any

class Node(ABC):
    def __init__(self, id: Any, properties: Dict[str, Any]):
        self.id = id
        self.properties = properties

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the node to a dictionary representation.
        """
        pass

class Relationship(ABC):
    def __init__(self, start_node: Node, end_node: Node, rel_type: str, properties: Dict[str, Any] = None):
        self.start_node = start_node
        self.end_node = end_node
        self.rel_type = rel_type
        self.properties = properties or {}

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the relationship to a dictionary representation.
        """
        pass
