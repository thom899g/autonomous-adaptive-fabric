import logging
from typing import Dict, List, Optional
from .fabric_network import FabricManager

logger = logging.getLogger(__name__)

class IntegrationManager:
    def __init__(self):
        self.fabric_manager = FabricManager()
        self.active_integrations = {}  # type: Dict[str, str]

    def integrate_module(self, module_id: str, fabric_node_id: str) -> None:
        """Integrate a new module into the fabric network."""
        try:
            if not self._is_module_id_valid(module_id):
                raise ValueError("Invalid module ID provided.")
            
            logger.info(f"Initializing integration of module {module_id} with node {fabric_node_id}.")
            self.fabric_manager.add_node(fabric_node_id)
            self.active_integrations[module_id] = fabric_node_id
            logger.info(f"Module {module_id} successfully integrated with node {fabric_node_id}.")
        except Exception as e:
            logger.error(f"Integration failed for module {module_id}: {str(e)}")

    def disconnect_module(self, module_id: str) -> None:
        """Disconnect a module from the fabric network."""
        try:
            if module_id not in self.active_integrations:
                raise KeyError(f"Module {module_id} is not integrated.")
            
            node_id = self.active_integrations.pop(module_id)
            logger.info(f"Initializing disconnection of module {module_id} from node {node_id}.")
            self.fabric_manager.remove_node(node_id)
            logger.info(f"Module {module_id} successfully disconnected from node {node_id}.")
        except Exception as e:
            logger.error(f"Disconnection failed for module {module_id}: {str(e)}")

    def _is_module_id_valid(self, module_id: str) -> bool:
        """Validate a module