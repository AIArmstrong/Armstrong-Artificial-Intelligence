"""
Research Engine Main Orchestrator
Coordinates all neural modules and provides the main interface.
"""

import logging
import time
from typing import Dict, Any, Optional

from utility_modules.base_neural_module import NeuralModuleManager
from utility_modules.config_manager import ConfigManager
from utility_modules.neural_intelligence_triggers import NeuralIntelligenceTriggers

from core_modules.adaptive_neural_elasticity import AdaptiveNeuralElasticity
from core_modules.quantum_epistemic_validator import QuantumEpistemicValidator
from core_modules.contextual_emotional_intelligence import ContextualEmotionalIntelligence
from core_modules.neural_metacognition_engine import NeuralMetacognitionEngine
from core_modules.neural_creativity_synthesizer import NeuralCreativitySynthesizer

class ResearchEngine:
    """Main orchestrator for the hyper-aware and responsive research engine."""
    
    def __init__(self, config_file: str = "config.json"):
        self.logger = logging.getLogger("research_engine")
        self.config_manager = ConfigManager(config_file)
        self.module_manager = NeuralModuleManager()
        self.triggers = NeuralIntelligenceTriggers(self.module_manager)
        
        # Initialize all neural modules
        self._initialize_modules()
        
        self.logger.info("Research Engine initialized successfully")

    def _initialize_modules(self) -> None:
        """Initialize and register all neural modules."""
        modules = [
            AdaptiveNeuralElasticity(self.config_manager),
            QuantumEpistemicValidator(self.config_manager),
            ContextualEmotionalIntelligence(self.config_manager),
            NeuralMetacognitionEngine(self.config_manager),
            NeuralCreativitySynthesizer(self.config_manager)
        ]
        
        for module in modules:
            self.module_manager.register_module(module)
            module.activate()
            self.logger.info(f"Initialized and activated: {module.module_name}")

    def process_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Process a research request through the neural system."""
        self.logger.info(f"Processing request: {request.get('type', 'unknown')}")
        
        # Evaluate triggers based on request context
        system_state = self._extract_system_state(request)
        triggered_modules = self.triggers.evaluate_triggers(system_state)
        
        results = {}
        
        # Route request to appropriate modules based on type
        request_type = request.get("type", "general")
        
        if request_type == "validation" or "QuantumEpistemicValidator" in triggered_modules:
            validator = self.module_manager.get_module("QuantumEpistemicValidator")
            if validator:
                results["validation"] = validator.process(request.get("data", {}))
        
        if request_type == "creative" or "NeuralCreativitySynthesizer" in triggered_modules:
            synthesizer = self.module_manager.get_module("NeuralCreativitySynthesizer")
            if synthesizer:
                results["creativity"] = synthesizer.process(request.get("concepts", []))
        
        if "emotional_context" in request or "ContextualEmotionalIntelligence" in triggered_modules:
            emotional_ai = self.module_manager.get_module("ContextualEmotionalIntelligence")
            if emotional_ai:
                emotional_input = {
                    "user_context": request.get("context", ""),
                    "emotional_tone": request.get("emotional_tone", "neutral")
                }
                results["emotional_adjustment"] = emotional_ai.process(emotional_input)
        
        if "AdaptiveNeuralElasticity" in triggered_modules:
            elasticity = self.module_manager.get_module("AdaptiveNeuralElasticity")
            if elasticity:
                results["optimization"] = elasticity.process(True)  # Trigger optimization
        
        if "NeuralMetacognitionEngine" in triggered_modules:
            metacognition = self.module_manager.get_module("NeuralMetacognitionEngine")
            if metacognition:
                results["introspection"] = metacognition.process(True)  # Trigger introspection
        
        return {
            "status": "success",
            "request_id": request.get("id", f"req_{int(time.time())}"),
            "results": results,
            "triggered_modules": triggered_modules,
            "system_performance": self.module_manager.get_system_performance()
        }

    def _extract_system_state(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Extract system state information from the request."""
        system_performance = self.module_manager.get_system_performance()
        
        # Calculate overall system metrics
        overall_confidence = 1.0
        overall_efficiency = 1.0
        
        if system_performance:
            confidences = [perf.get("confidence", 1.0) for perf in system_performance.values()]
            efficiencies = [perf.get("efficiency", 1.0) for perf in system_performance.values()]
            
            overall_confidence = sum(confidences) / len(confidences) if confidences else 1.0
            overall_efficiency = sum(efficiencies) / len(efficiencies) if efficiencies else 1.0
        
        return {
            "performance": {"efficiency": overall_efficiency},
            "confidence": overall_confidence,
            "task_type": request.get("type", "general"),
            "emotional_tone": request.get("emotional_tone"),
            "user_emotion": request.get("user_emotion"),
            "generate_ideas": request.get("generate_ideas", False),
            "recent_errors": 0,  # Would be tracked in a real system
            "force_introspection": request.get("force_introspection", False)
        }

    def get_system_status(self) -> Dict[str, Any]:
        """Get comprehensive system status."""
        return {
            "modules": list(self.module_manager.modules.keys()),
            "performance": self.module_manager.get_system_performance(),
            "config": self.config_manager.get_config()
        }

# Example Usage (for testing/demonstration)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize the research engine
    engine = ResearchEngine()
    
    print("\n--- System Status ---")
    status = engine.get_system_status()
    print(f"Active modules: {status['modules']}")
    
    print("\n--- Processing validation request ---")
    validation_request = {
        "id": "val_001",
        "type": "validation",
        "data": {"data_to_validate": "This is high-quality research data."}
    }
    result1 = engine.process_request(validation_request)
    print(f"Validation result: {result1['results'].get('validation', {}).get('is_valid')}")
    
    print("\n--- Processing creative request ---")
    creative_request = {
        "id": "cre_001",
        "type": "creative",
        "concepts": ["machine learning", "sustainability", "healthcare"]
    }
    result2 = engine.process_request(creative_request)
    print(f"Creative ideas: {result2['results'].get('creativity', {}).get('novel_ideas', [])}")
    
    print("\n--- Processing emotional context request ---")
    emotional_request = {
        "id": "emo_001",
        "type": "general",
        "context": "I'm feeling frustrated with the slow progress",
        "emotional_tone": "frustrated",
        "emotional_context": True
    }
    result3 = engine.process_request(emotional_request)
    print(f"Emotional adjustment: {result3['results'].get('emotional_adjustment', {}).get('adjusted_attention', {})}")
    
    print(f"\n--- Final System Performance ---")
    final_performance = engine.get_system_status()['performance']
    for module, perf in final_performance.items():
        print(f"{module}: Confidence={perf.get('confidence', 0):.3f}, Efficiency={perf.get('efficiency', 0):.3f}")

