"""
Configuration Manager for Neural Modules.
Handles loading and managing configurations for various modules.
"""

import json
from typing import Dict, Any, Optional
import os

class ConfigManager:
    """Manages configuration settings for the research engine and its modules."""
    
    def __init__(self, config_file: str = 'config.json'):
        self.config_file = config_file
        self.config: Dict[str, Any] = {}
        self._load_config()

    def _load_config(self) -> None:
        """Loads configuration from the specified JSON file."""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = self._default_config()
            self.save_config()

    def _default_config(self) -> Dict[str, Any]:
        """Returns a default configuration dictionary."""
        return {
            "general": {
                "log_level": "INFO",
                "data_directory": "./data"
            },
            "AdaptiveNeuralElasticity": {
                "optimization_interval_seconds": 60,
                "performance_threshold": 0.85
            },
            "QuantumEpistemicValidator": {
                "accuracy_threshold": 0.9999,
                "simulation_depth": 1000
            },
            "ContextualEmotionalIntelligence": {
                "emotion_model_path": "./models/emotion_model.pkl",
                "adjustment_sensitivity": 0.75
            },
            "NeuralMetacognitionEngine": {
                "introspection_frequency_minutes": 30,
                "error_reduction_target": 0.25
            },
            "NeuralCreativitySynthesizer": {
                "idea_generation_rate": 5,
                "validation_strictness": 0.9
            }
        }

    def get_config(self, module_name: Optional[str] = None) -> Dict[str, Any]:
        """Retrieves the configuration for a specific module or the entire config."""
        if module_name:
            return self.config.get(module_name, {})
        return self.config

    def update_config(self, module_name: str, new_settings: Dict[str, Any]) -> None:
        """Updates configuration settings for a specific module."""
        if module_name not in self.config:
            self.config[module_name] = {}
        self.config[module_name].update(new_settings)
        self.save_config()

    def save_config(self) -> None:
        """Saves the current configuration to the JSON file."""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=4)

# Example Usage (for testing/demonstration)
if __name__ == "__main__":
    # Create a temporary config file for demonstration
    temp_config_file = "temp_config.json"
    if os.path.exists(temp_config_file):
        os.remove(temp_config_file)

    config_manager = ConfigManager(temp_config_file)
    print("Initial Config:", config_manager.get_config())

    # Update a setting
    config_manager.update_config("general", {"log_level": "DEBUG"})
    print("Updated General Config:", config_manager.get_config("general"))

    # Add a new module config
    config_manager.update_config("NewModule", {"setting1": "value1"})
    print("Config with NewModule:", config_manager.get_config("NewModule"))

    # Verify saved config by loading a new instance
    new_config_manager = ConfigManager(temp_config_file)
    print("Loaded Config (new instance):", new_config_manager.get_config("general"))

    # Clean up temporary file
    os.remove(temp_config_file)


