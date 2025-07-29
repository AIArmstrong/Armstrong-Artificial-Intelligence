"""
Neural Intelligence Triggers
Manages conditional activation of neural modules based on system state.
"""

from typing import Dict, Any, List, Callable
import logging
from utility_modules.base_neural_module import NeuralModuleManager

class NeuralIntelligenceTriggers:
    """Manages conditional activation of neural modules based on triggers."""
    
    def __init__(self, module_manager: NeuralModuleManager):
        self.module_manager = module_manager
        self.logger = logging.getLogger("neural.triggers")
        self.trigger_rules: Dict[str, Dict[str, Any]] = {
            "dynamic_optimization_needed": {
                "condition": self._check_optimization_needed,
                "modules": ["AdaptiveNeuralElasticity", "NeuralCollaborationGraph"]
            },
            "uncertainty_detected": {
                "condition": self._check_uncertainty_detected,
                "modules": ["QuantumEpistemicValidator", "PredictiveRiskMitigation"]
            },
            "emotional_context_detected": {
                "condition": self._check_emotional_context,
                "modules": ["ContextualEmotionalIntelligence", "NeuralAttentionRouter"]
            },
            "creativity_needed": {
                "condition": self._check_creativity_needed,
                "modules": ["NeuralCreativitySynthesizer", "CognitiveSurrogates"]
            },
            "self_review_needed": {
                "condition": self._check_self_review_needed,
                "modules": ["NeuralMetacognitionEngine", "ContinuousCohesionMonitor"]
            }
        }

    def evaluate_triggers(self, system_state: Dict[str, Any]) -> List[str]:
        """Evaluates all triggers and returns list of modules to activate."""
        modules_to_activate = []
        
        for trigger_name, trigger_config in self.trigger_rules.items():
            condition_func = trigger_config["condition"]
            if condition_func(system_state):
                self.logger.info(f"Trigger activated: {trigger_name}")
                modules_to_activate.extend(trigger_config["modules"])
        
        return list(set(modules_to_activate))  # Remove duplicates

    def _check_optimization_needed(self, system_state: Dict[str, Any]) -> bool:
        """Checks if dynamic optimization is needed."""
        performance = system_state.get("performance", {})
        return performance.get("efficiency", 1.0) < 0.85

    def _check_uncertainty_detected(self, system_state: Dict[str, Any]) -> bool:
        """Checks if uncertainty is detected in the system."""
        confidence = system_state.get("confidence", 1.0)
        return confidence < 0.9

    def _check_emotional_context(self, system_state: Dict[str, Any]) -> bool:
        """Checks if emotional context is detected."""
        return "emotional_tone" in system_state or "user_emotion" in system_state

    def _check_creativity_needed(self, system_state: Dict[str, Any]) -> bool:
        """Checks if creativity synthesis is needed."""
        return system_state.get("task_type") == "creative" or system_state.get("generate_ideas", False)

    def _check_self_review_needed(self, system_state: Dict[str, Any]) -> bool:
        """Checks if self-review/introspection is needed."""
        errors = system_state.get("recent_errors", 0)
        return errors > 2 or system_state.get("force_introspection", False)

# Example Usage (for testing/demonstration)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize module manager and triggers
    module_manager = NeuralModuleManager()
    triggers = NeuralIntelligenceTriggers(module_manager)

    print("\n--- Testing trigger evaluation ---")
    
    # Test case 1: Low performance
    state1 = {"performance": {"efficiency": 0.8}}
    activated1 = triggers.evaluate_triggers(state1)
    print(f"State 1 - Low performance: {activated1}")

    # Test case 2: Low confidence
    state2 = {"confidence": 0.85}
    activated2 = triggers.evaluate_triggers(state2)
    print(f"State 2 - Low confidence: {activated2}")

    # Test case 3: Emotional context
    state3 = {"emotional_tone": "frustrated", "user_emotion": "angry"}
    activated3 = triggers.evaluate_triggers(state3)
    print(f"State 3 - Emotional context: {activated3}")

    # Test case 4: Creative task
    state4 = {"task_type": "creative", "generate_ideas": True}
    activated4 = triggers.evaluate_triggers(state4)
    print(f"State 4 - Creative task: {activated4}")

    # Test case 5: Multiple triggers
    state5 = {"performance": {"efficiency": 0.7}, "confidence": 0.8, "recent_errors": 3}
    activated5 = triggers.evaluate_triggers(state5)
    print(f"State 5 - Multiple triggers: {activated5}")

