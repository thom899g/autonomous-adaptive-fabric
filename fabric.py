import logging
from typing import Dict, List, Optional
from .ml_adapter import MLAdapter
from .error_handling import ErrorHandler

logger = logging.getLogger(__name__)

class FabricNode:
    def __init__(self):
        self.connections = {}  # type: Dict[str, str]
        self.ml_adapter = MLAdapter()
        self.error_handler = ErrorHandler()

    def connect(self, node_id: str, endpoint: str) -> None:
        """Establish a connection to another node in the fabric."""
        try:
            if not self._is_endpoint_valid(endpoint):
                raise ValueError("Invalid endpoint provided.")
            
            logger.info(f"Attempting to establish connection with node {node_id} at endpoint {endpoint}.")
            self.connections[node_id] = endpoint
            self.ml_adapter.train_on_connection(node_id, endpoint)
            logger.info(f"Successfully connected to node {node_id}.")
        except Exception as e:
            self.error_handler.handle_error(e, f"Connection attempt failed for node {node_id}.")

    def disconnect(self, node_id: str) -> None:
        """Remove a connection from another node."""
        try:
            if node_id not in self.connections:
                raise KeyError(f"No existing connection with node {node_id}.")
            
            endpoint = self.connections.pop(node_id)
            logger.info(f"Disconnected from node {node_id} at endpoint {endpoint}.")
            self.ml_adapter.update_on_disconnection(node_id, endpoint)
        except Exception as e:
            self.error_handler.handle_error(e, f"Disconnection failed for node {node_id}.")

    def _is_endpoint_valid(self, endpoint: str) -> bool:
        """Validate the endpoint format."""
        return len(endpoint) > 0 and isinstance(endpoint, str)

class FabricNetwork:
    def __init__(self):
        self.nodes = {}  # type: Dict[str, FabricNode]

    def add_node(self, node_id: str) -> None:
        """Add a new node to the fabric network."""
        try:
            if not self._is_node_id_valid(node_id):
                raise ValueError("Invalid node ID provided.")
            
            logger.info(f"Initializing new node {node_id}.")
            self.nodes[node_id] = FabricNode()
            logger.info(f"Node {node_id} added successfully.")
        except Exception as e:
            logger.error(f"Failed to add node {node_id}: {str(e)}")

    def remove_node(self, node_id: str) -> None:
        """Remove a node from the fabric network."""
        try:
            if node_id not in self.nodes:
                raise KeyError(f"Node {node_id} does not exist.")
            
            logger.info(f"Removing node {node_id}.")
            del self.nodes[node_id]
            logger.info(f"Node {node_id} removed successfully.")
        except Exception as e:
            logger.error(f"Failed to remove node {node_id}: {str(e)}")

    def _is_node_id_valid(self, node_id: str) -> bool:
        """Validate the node ID format."""
        return len(node_id) > 0 and isinstance(node_id, str)

class FabricManager:
    def __init__(self):
        self.network = FabricNetwork()
        self.active_connections = {}  # type: Dict[str, List[str]]

    def connect_nodes(self, source_node: str, target_node: str, endpoint: str) -> None:
        """Connect two nodes in the fabric network."""
        try:
            if not self._are_nodes_valid(source_node, target_node):
                raise ValueError("Invalid node IDs provided.")
            
            logger.info(f"Initializing connection between {source_node} and {target_node}.")
            self.network.nodes[source_node].connect(target_node, endpoint)
            self.active_connections.setdefault(source_node, []).append(target_node)
            logger.info(f"Successfully connected {source_node} to {target_node}.")
        except Exception as e:
            logger.error(f"Connection failed between {source_node} and {target_node}: {str(e)}")

    def disconnect_nodes(self, source_node: str, target_node: str) -> None:
        """Disconnect two nodes in the fabric network."""
        try:
            if not self._are_nodes_valid(source_node, target_node):
                raise ValueError("Invalid node IDs provided.")
            
            logger.info(f"Initializing disconnection between {source_node} and {target_node}.")
            self.network.nodes[source_node].disconnect(target_node)
            if source_node in self.active_connections:
                self.active_connections[source_node].remove(target_node)
            logger.info(f"Successfully disconnected {source_node} from {target_node}.")
        except Exception as e:
            logger.error(f"Disconnection failed between {source_node} and {target_node}: {str(e)}")

    def _are_nodes_valid(self, *node_ids: str) -> bool:
        """Validate multiple node IDs."""
        return all(node_id in self.network.nodes for node_id in node_ids)

    def get_connection_status(self, source_node: str, target_node: str) -> Optional[str]:
        """Get the status of a connection between two nodes."""
        try:
            if not self._are_nodes_valid(source_node, target_node):
                raise ValueError("Invalid node IDs provided.")
            
            logger.info(f"Checking connection status between {source_node} and {target_node}.")
            return "active" if target_node in self.active_connections.get(source_node, []) else "inactive"
        except Exception as e:
            logger.error(f"Failed to check connection status: {str(e)}")
            return None

    def get_all_nodes(self) -> Dict[str, FabricNode]:
        """Return all nodes in the fabric network."""
        return self.network.nodes