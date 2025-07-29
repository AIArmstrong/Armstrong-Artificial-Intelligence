"""
Neural Metacognition Engine Module - Enhanced Version
Enables self-awareness and introspection with real-time QEV feedback loops.
"""

from typing import Any, Dict, List, Optional, Tuple
import time
import logging
from collections import deque, defaultdict
import threading

from utility_modules.base_neural_module import BaseNeuralModule, NeuralMetrics
from utility_modules.config_manager import ConfigManager
from utility_modules.neural_messaging_system import neural_messaging, MessageType
from utility_modules.system_health_dashboard import system_health


class BiasDetector:
    """Advanced bias detection system for neural decision pathways."""
    
    def __init__(self):
        self.bias_patterns = {
            "confirmation_bias": self._detect_confirmation_bias,
            "anchoring_bias": self._detect_anchoring_bias,
            "availability_bias": self._detect_availability_bias,
            "confidence_bias": self._detect_confidence_bias
        }
        self.logger = logging.getLogger("neural.nme.bias")
        
    def detect_biases(self, decisions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect various cognitive biases in decision patterns."""
        detected_biases = []
        
        for bias_name, detector_func in self.bias_patterns.items():
            bias_instances = detector_func(decisions)
            for instance in bias_instances:
                detected_biases.append({
                    "bias_type": bias_name,
                    "severity": instance["severity"],
                    "affected_decisions": instance["affected_decisions"],
                    "confidence": instance["confidence"],
                    "timestamp": time.time()
                })
                
        return detected_biases
        
    def _detect_confirmation_bias(self, decisions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect confirmation bias patterns."""
        biases = []
        if len(decisions) < 3:
            return biases
            
        # Look for patterns of consistently high confidence despite poor outcomes
        recent_decisions = decisions[-10:]
        high_confidence_poor_outcome = [
            d for d in recent_decisions 
            if d.get("confidence", 0) > 0.8 and d.get("outcome_quality", 1.0) < 0.6
        ]
        
        if len(high_confidence_poor_outcome) >= 3:
            biases.append({
                "severity": min(1.0, len(high_confidence_poor_outcome) * 0.2),
                "affected_decisions": [d.get("id") for d in high_confidence_poor_outcome],
                "confidence": 0.8
            })
            
        return biases
        
    def _detect_anchoring_bias(self, decisions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect anchoring bias patterns."""
        biases = []
        if len(decisions) < 5:
            return biases
            
        # Look for decisions that are too similar to the first decision in a sequence
        decision_values = [d.get("decision_value", 0.5) for d in decisions[-10:]]
        if len(set(decision_values)) < len(decision_values) * 0.6:  # Too little variation
            biases.append({
                "severity": 0.6,
                "affected_decisions": [d.get("id") for d in decisions[-5:]],
                "confidence": 0.7
            })
            
        return biases
        
    def _detect_availability_bias(self, decisions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect availability bias patterns."""
        biases = []
        if len(decisions) < 5:
            return biases
            
        # Look for over-reliance on recent information
        recent_weights = [d.get("recency_weight", 0.5) for d in decisions[-5:]]
        if sum(recent_weights) / len(recent_weights) > 0.8:
            biases.append({
                "severity": 0.5,
                "affected_decisions": [d.get("id") for d in decisions[-5:]],
                "confidence": 0.6
            })
            
        return biases
        
    def _detect_confidence_bias(self, decisions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect overconfidence or underconfidence bias."""
        biases = []
        if len(decisions) < 5:
            return biases
            
        confidences = [d.get("confidence", 0.5) for d in decisions[-10:]]
        avg_confidence = sum(confidences) / len(confidences)
        
        # Overconfidence
        if avg_confidence > 0.9:
            biases.append({
                "severity": (avg_confidence - 0.9) * 2,
                "affected_decisions": [d.get("id") for d in decisions[-5:]],
                "confidence": 0.8
            })
            
        # Underconfidence  
        elif avg_confidence < 0.3:
            biases.append({
                "severity": (0.3 - avg_confidence) * 2,
                "affected_decisions": [d.get("id") for d in decisions[-5:]],
                "confidence": 0.7
            })
            
        return biases


class QEVFeedbackLoop:
    """Real-time feedback loop integration with Quantum Epistemic Validator."""
    
    def __init__(self, parent_module):
        self.parent_module = parent_module
        self.qev_feedback_history = deque(maxlen=1000)
        self.validation_adjustments = {}
        self.logger = logging.getLogger("neural.nme.qevloop")
        
    def process_qev_feedback(self, qev_message: Dict[str, Any]):
        """Process feedback from QEV and adjust introspection accordingly."""
        feedback_data = {
            "timestamp": time.time(),
            "qev_confidence": qev_message.get("confidence", 0.0),
            "is_accurate": qev_message.get("is_accurate", False),
            "adaptive_threshold": qev_message.get("adaptive_threshold", 0.9),
            "bayesian_prior": qev_message.get("bayesian_prior", 0.9)
        }
        
        self.qev_feedback_history.append(feedback_data)
        
        # Adjust introspection frequency based on QEV accuracy
        self._adjust_introspection_frequency(feedback_data)
        
        # Influence bias detection sensitivity
        self._adjust_bias_sensitivity(feedback_data)
        
        self.logger.info(f"Processed QEV feedback: confidence={feedback_data['qev_confidence']:.3f}, accurate={feedback_data['is_accurate']}")
        
    def _adjust_introspection_frequency(self, feedback_data: Dict[str, Any]):
        """Adjust how often introspection occurs based on QEV performance."""
        base_frequency = self.parent_module.config.get("introspection_frequency_minutes", 30)
        
        # If QEV is showing low accuracy, increase introspection frequency
        if feedback_data["qev_confidence"] < 0.8:
            adjustment_factor = 0.7  # 30% faster introspection
            new_frequency = base_frequency * adjustment_factor
            self.parent_module.dynamic_introspection_frequency = new_frequency
            self.logger.info(f"Increased introspection frequency to {new_frequency:.1f} minutes due to low QEV confidence")
            
        # If QEV is very accurate, can reduce frequency slightly
        elif feedback_data["qev_confidence"] > 0.95:
            adjustment_factor = 1.2  # 20% slower introspection
            new_frequency = min(60, base_frequency * adjustment_factor)  # Cap at 60 minutes
            self.parent_module.dynamic_introspection_frequency = new_frequency
            self.logger.info(f"Reduced introspection frequency to {new_frequency:.1f} minutes due to high QEV confidence")
            
    def _adjust_bias_sensitivity(self, feedback_data: Dict[str, Any]):
        """Adjust bias detection sensitivity based on QEV feedback."""
        if feedback_data["qev_confidence"] < 0.7:
            # Low QEV confidence might indicate systemic biases
            self.parent_module.bias_detection_sensitivity = min(1.0, 
                self.parent_module.bias_detection_sensitivity + 0.1)
            self.logger.info("Increased bias detection sensitivity due to low QEV confidence")
            
    def get_qev_integration_report(self) -> Dict[str, Any]:
        """Get report on QEV integration effectiveness."""
        if not self.qev_feedback_history:
            return {"status": "no_feedback", "integration_score": 0.0}
            
        recent_feedback = list(self.qev_feedback_history)[-50:]
        avg_confidence = sum(f["qev_confidence"] for f in recent_feedback) / len(recent_feedback)
        accuracy_rate = sum(1 for f in recent_feedback if f["is_accurate"]) / len(recent_feedback)
        
        return {
            "status": "active",
            "integration_score": (avg_confidence + accuracy_rate) / 2,
            "avg_qev_confidence": avg_confidence,
            "qev_accuracy_rate": accuracy_rate,
            "feedback_count": len(self.qev_feedback_history),
            "recent_adjustments": self.validation_adjustments
        }


class NeuralMetacognitionEngine(BaseNeuralModule):
    """Enhanced metacognition engine with real-time QEV feedback integration."""
    
    def __init__(self, config_manager: ConfigManager, module_name: str = "NeuralMetacognitionEngine"):
        super().__init__(module_name, config_manager.get_config(module_name))
        self.config_manager = config_manager
        self.logger = logging.getLogger(f"neural.{module_name}")
        self.decision_history: List[Dict[str, Any]] = []
        self.last_introspection_time = time.time()
        self.bias_detector = BiasDetector()
        self.qev_feedback_loop = QEVFeedbackLoop(self)
        
        # Dynamic parameters influenced by QEV feedback
        self.dynamic_introspection_frequency = self.config.get("introspection_frequency_minutes", 30)
        self.bias_detection_sensitivity = 1.0
        
        # Performance tracking
        self.introspection_effectiveness_history = deque(maxlen=100)
        self.self_correction_outcomes = deque(maxlen=100)
        
        # Threading for real-time operations
        self.processing_lock = threading.Lock()
        
        # Register with health dashboard
        system_health.register_module(self.module_name)
        
        # Subscribe to messaging system
        self._subscribe_to_messages()
        
    def _subscribe_to_messages(self):
        """Subscribe to relevant message types."""
        neural_messaging.subscribe(
            self.module_name,
            self._handle_message,
            [MessageType.VALIDATION_RESULT, MessageType.STATE_UPDATE, 
             MessageType.PERFORMANCE_METRIC, MessageType.CREATIVE_INSIGHT]
        )
        
    def _handle_message(self, message):
        """Handle incoming messages from other modules."""
        with self.processing_lock:
            if message.message_type == MessageType.VALIDATION_RESULT:
                # Process QEV feedback
                self.qev_feedback_loop.process_qev_feedback(message.payload)
                
                # Immediately influence current validation strictness if needed
                if message.payload.get("confidence", 0) < 0.6:
                    neural_messaging.send_direct(
                        self.module_name,
                        "QuantumEpistemicValidator",
                        MessageType.INTROSPECTION_REPORT,
                        {
                            "detected_biases": ["low_confidence_pattern"],
                            "adjustment_recommendation": "increase_strictness",
                            "urgency": "high"
                        },
                        priority=8
                    )
                    
            elif message.message_type == MessageType.STATE_UPDATE:
                # Record decision from other modules
                if "decision" in message.payload:
                    self._record_external_decision(message.sender, message.payload["decision"])
                    
            elif message.message_type == MessageType.CREATIVE_INSIGHT:
                # Monitor creative outputs for quality patterns
                if "novelty_score" in message.payload:
                    self._analyze_creativity_patterns(message.payload)

    def validate_input(self, input_data: Any) -> bool:
        """Validates the input data for metacognitive introspection."""
        return isinstance(input_data, list) or isinstance(input_data, bool)

    def process(self, input_data: Any) -> Dict[str, Any]:
        """Performs enhanced metacognitive introspection and self-correction."""
        if not self.is_active:
            self.logger.warning(f"{self.module_name} is inactive. Cannot process.")
            return {"status": "inactive", "introspection_report": {}}

        if not self.validate_input(input_data):
            self.logger.error(f"Invalid input data for {self.module_name}: {input_data}")
            return {"status": "error", "message": "Invalid input data"}

        start_time = time.time()
        
        with self.processing_lock:
            if isinstance(input_data, list):
                self.decision_history.extend(input_data)
                # Keep history from growing indefinitely
                if len(self.decision_history) > 1000:
                    self.decision_history = self.decision_history[-1000:]

            introspection_needed = False
            if isinstance(input_data, bool) and input_data is True:  # Explicit trigger
                introspection_needed = True
            elif (time.time() - self.last_introspection_time) > self.dynamic_introspection_frequency * 60:
                introspection_needed = True
                self.logger.info("Dynamic introspection frequency reached. Triggering introspection.")

            introspection_report = {}
            if introspection_needed:
                introspection_report = self._enhanced_introspection(self.decision_history)
                self._apply_enhanced_self_correction(introspection_report)
                self.last_introspection_time = time.time()
                
                # Broadcast introspection results to influence other modules
                neural_messaging.broadcast(
                    self.module_name,
                    MessageType.INTROSPECTION_REPORT,
                    introspection_report,
                    priority=7
                )
                
                self.logger.info(f"Enhanced introspection complete. Detected {len(introspection_report.get('detected_biases', []))} biases")
            else:
                self.logger.info("No introspection needed at this time.")

        end_time = time.time()
        processing_time = end_time - start_time

        # Record metrics
        metrics = NeuralMetrics(
            accuracy=introspection_report.get("quality_score", 1.0),
            processing_time=processing_time,
            confidence=introspection_report.get("confidence", 1.0),
            efficiency=1.0 / (processing_time + 0.001),
            timestamp=time.time()
        )
        self.record_metrics(metrics)
        
        # Update health dashboard
        system_health.update_module_health(
            self.module_name,
            is_active=True,
            performance_score=introspection_report.get("quality_score", 1.0),
            error_count=len(introspection_report.get("detected_biases", []))
        )

        return {
            "status": "success", 
            "introspection_report": introspection_report, 
            "qev_integration": self.qev_feedback_loop.get_qev_integration_report(),
            "dynamic_parameters": {
                "introspection_frequency": self.dynamic_introspection_frequency,
                "bias_sensitivity": self.bias_detection_sensitivity
            },
            "metrics": metrics
        }

    def _enhanced_introspection(self, recent_decisions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Performs enhanced introspection with advanced bias detection."""
        self.logger.debug(f"Analyzing {len(recent_decisions)} recent decisions for enhanced introspection.")
        
        # Basic quality analysis
        quality_analysis = self._analyze_decision_quality(recent_decisions)
        
        # Advanced bias detection
        detected_biases = self.bias_detector.detect_biases(recent_decisions)
        
        # Apply sensitivity adjustment
        filtered_biases = []
        for bias in detected_biases:
            if bias["confidence"] * self.bias_detection_sensitivity >= 0.5:
                filtered_biases.append(bias)
                
        # Pattern analysis
        patterns = self._analyze_decision_patterns(recent_decisions)
        
        # Integration with QEV feedback
        qev_influence = self._analyze_qev_influence()
        
        # Calculate overall confidence in introspection
        introspection_confidence = self._calculate_introspection_confidence(
            quality_analysis, filtered_biases, patterns, qev_influence
        )
        
        report = {
            "quality_score": quality_analysis["overall_quality"],
            "detected_biases": filtered_biases,
            "decision_patterns": patterns,
            "qev_influence": qev_influence,
            "confidence": introspection_confidence,
            "recommendations": self._generate_improvement_recommendations(
                quality_analysis, filtered_biases, patterns
            )
        }
        
        # Track introspection effectiveness
        self.introspection_effectiveness_history.append({
            "timestamp": time.time(),
            "biases_detected": len(filtered_biases),
            "quality_score": quality_analysis["overall_quality"],
            "confidence": introspection_confidence
        })
        
        return report
        
    def _analyze_decision_quality(self, decisions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze overall quality of recent decisions."""
        if not decisions:
            return {"overall_quality": 1.0, "quality_trend": "stable"}
            
        qualities = [d.get("quality", 1.0) for d in decisions]
        confidences = [d.get("confidence", 1.0) for d in decisions]
        outcomes = [d.get("outcome_quality", 1.0) for d in decisions]
        
        overall_quality = (sum(qualities) + sum(outcomes)) / (2 * len(decisions))
        avg_confidence = sum(confidences) / len(confidences)
        
        # Calculate trend
        if len(qualities) >= 5:
            recent_quality = sum(qualities[-5:]) / 5
            older_quality = sum(qualities[-10:-5]) / 5 if len(qualities) >= 10 else recent_quality
            if recent_quality > older_quality + 0.1:
                trend = "improving"
            elif recent_quality < older_quality - 0.1:
                trend = "declining"
            else:
                trend = "stable"
        else:
            trend = "insufficient_data"
            
        return {
            "overall_quality": overall_quality,
            "average_confidence": avg_confidence,
            "quality_trend": trend,
            "decision_count": len(decisions)
        }
        
    def _analyze_decision_patterns(self, decisions: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze patterns in decision-making."""
        if len(decisions) < 3:
            return {"pattern_confidence": 0.0, "identified_patterns": []}
            
        patterns = []
        
        # Temporal patterns
        decision_times = [d.get("timestamp", time.time()) for d in decisions]
        if len(decision_times) >= 5:
            time_diffs = [decision_times[i] - decision_times[i-1] for i in range(1, len(decision_times))]
            avg_time_diff = sum(time_diffs) / len(time_diffs)
            if avg_time_diff < 10:  # Very rapid decisions
                patterns.append({
                    "type": "rapid_decision_making",
                    "confidence": 0.8,
                    "impact": "potentially_hasty"
                })
                
        # Confidence patterns
        confidences = [d.get("confidence", 0.5) for d in decisions]
        confidence_variance = sum((c - sum(confidences)/len(confidences))**2 for c in confidences) / len(confidences)
        if confidence_variance < 0.01:  # Very consistent confidence
            patterns.append({
                "type": "overconfident_consistency",
                "confidence": 0.7,
                "impact": "potential_bias"
            })
            
        return {
            "pattern_confidence": 0.8 if patterns else 0.2,
            "identified_patterns": patterns
        }
        
    def _analyze_qev_influence(self) -> Dict[str, Any]:
        """Analyze how QEV feedback is influencing decision-making."""
        qev_report = self.qev_feedback_loop.get_qev_integration_report()
        
        # Calculate influence effectiveness
        recent_introspections = list(self.introspection_effectiveness_history)[-10:]
        if recent_introspections and qev_report["status"] == "active":
            pre_integration_quality = sum(i["quality_score"] for i in recent_introspections[:5]) / 5 if len(recent_introspections) >= 5 else 0.5
            post_integration_quality = sum(i["quality_score"] for i in recent_introspections[5:]) / len(recent_introspections[5:]) if len(recent_introspections) > 5 else 0.5
            
            influence_effectiveness = post_integration_quality - pre_integration_quality
        else:
            influence_effectiveness = 0.0
            
        return {
            "integration_status": qev_report["status"],
            "influence_effectiveness": influence_effectiveness,
            "integration_score": qev_report.get("integration_score", 0.0),
            "feedback_reliability": qev_report.get("qev_accuracy_rate", 0.0)
        }
        
    def _calculate_introspection_confidence(self, quality_analysis: Dict, biases: List, 
                                          patterns: Dict, qev_influence: Dict) -> float:
        """Calculate confidence in the introspection results."""
        base_confidence = 0.8
        
        # Adjust based on data quality
        if quality_analysis["decision_count"] < 5:
            base_confidence *= 0.7
            
        # Adjust based on QEV integration
        if qev_influence["integration_status"] == "active":
            base_confidence *= (1 + qev_influence["integration_score"] * 0.2)
            
        # Adjust based on bias detection consistency
        if len(biases) > 0:
            avg_bias_confidence = sum(b["confidence"] for b in biases) / len(biases)
            base_confidence = (base_confidence + avg_bias_confidence) / 2
            
        return min(1.0, base_confidence)
        
    def _generate_improvement_recommendations(self, quality_analysis: Dict, 
                                            biases: List, patterns: Dict) -> List[str]:
        """Generate actionable improvement recommendations."""
        recommendations = []
        
        if quality_analysis["quality_trend"] == "declining":
            recommendations.append("Decision quality is declining - review recent decision criteria")
            
        if quality_analysis["average_confidence"] > 0.9:
            recommendations.append("High confidence levels detected - verify against actual outcomes")
            
        for bias in biases:
            if bias["severity"] > 0.6:
                recommendations.append(f"Address {bias['bias_type']} - severity: {bias['severity']:.2f}")
                
        for pattern in patterns.get("identified_patterns", []):
            if pattern["impact"] in ["potentially_hasty", "potential_bias"]:
                recommendations.append(f"Monitor {pattern['type']} pattern - {pattern['impact']}")
                
        if not recommendations:
            recommendations.append("Decision-making appears healthy - maintain current standards")
            
        return recommendations

    def _apply_enhanced_self_correction(self, introspection_report: Dict[str, Any]) -> None:
        """Apply enhanced self-correction mechanisms based on introspection findings."""
        detected_biases = introspection_report.get("detected_biases", [])
        recommendations = introspection_report.get("recommendations", [])
        
        correction_actions = []
        
        if detected_biases:
            self.logger.warning(f"Applying enhanced self-correction for {len(detected_biases)} detected biases")
            
            for bias in detected_biases:
                correction_action = self._create_bias_correction_action(bias)
                correction_actions.append(correction_action)
                
                # Send targeted correction messages to relevant modules
                if bias["bias_type"] == "confidence_bias":
                    neural_messaging.send_direct(
                        self.module_name,
                        "QuantumEpistemicValidator",
                        MessageType.INTROSPECTION_REPORT,
                        {"bias_correction": bias, "recommended_action": correction_action},
                        priority=7
                    )
                    
        # Record correction outcomes for effectiveness tracking
        self.self_correction_outcomes.append({
            "timestamp": time.time(),
            "corrections_applied": len(correction_actions),
            "bias_types": [b["bias_type"] for b in detected_biases],
            "recommendations_count": len(recommendations)
        })
        
        if correction_actions:
            self.logger.info(f"Applied {len(correction_actions)} self-correction actions")
        else:
            self.logger.info("No biases detected. System operating within normal parameters.")
            
    def _create_bias_correction_action(self, bias: Dict[str, Any]) -> Dict[str, Any]:
        """Create specific correction action for a detected bias."""
        action = {
            "bias_type": bias["bias_type"],
            "action_type": "parameter_adjustment",
            "timestamp": time.time()
        }
        
        if bias["bias_type"] == "confirmation_bias":
            action.update({
                "action": "increase_validation_diversity",
                "parameters": {"validation_sources": 3, "confidence_threshold": 0.7}
            })
        elif bias["bias_type"] == "confidence_bias":
            action.update({
                "action": "adjust_confidence_calibration",
                "parameters": {"calibration_factor": 0.9}
            })
        else:
            action.update({
                "action": "general_bias_mitigation",
                "parameters": {"sensitivity_increase": 0.1}
            })
            
        return action
        
    def _record_external_decision(self, module_name: str, decision: Dict[str, Any]):
        """Record decisions made by other modules for comprehensive analysis."""
        enhanced_decision = {
            "id": f"{module_name}_{int(time.time())}",
            "source_module": module_name,
            "timestamp": time.time(),
            **decision
        }
        
        with self.processing_lock:
            self.decision_history.append(enhanced_decision)
            
    def _analyze_creativity_patterns(self, creative_payload: Dict[str, Any]):
        """Analyze patterns in creative outputs for quality assessment."""
        novelty_score = creative_payload.get("novelty_score", 0.5)
        if novelty_score < 0.3:
            # Low creativity might indicate cognitive rigidity
            self.logger.info("Low creativity detected - may indicate cognitive bias")
            
    def get_comprehensive_report(self) -> Dict[str, Any]:
        """Get comprehensive metacognition report."""
        return {
            "module_status": {
                "is_active": self.is_active,
                "decisions_analyzed": len(self.decision_history),
                "introspection_frequency": self.dynamic_introspection_frequency,
                "bias_sensitivity": self.bias_detection_sensitivity
            },
            "qev_integration": self.qev_feedback_loop.get_qev_integration_report(),
            "recent_performance": self.get_recent_performance(),
            "effectiveness_trend": self._calculate_effectiveness_trend(),
            "correction_history": list(self.self_correction_outcomes)[-10:]
        }
        
    def _calculate_effectiveness_trend(self) -> str:
        """Calculate trend in introspection effectiveness."""
        if len(self.introspection_effectiveness_history) < 4:
            return "insufficient_data"
            
        recent_effectiveness = list(self.introspection_effectiveness_history)[-3:]
        older_effectiveness = list(self.introspection_effectiveness_history)[-6:-3]
        
        recent_avg = sum(e["quality_score"] for e in recent_effectiveness) / len(recent_effectiveness)
        older_avg = sum(e["quality_score"] for e in older_effectiveness) / len(older_effectiveness)
        
        if recent_avg > older_avg + 0.1:
            return "improving"
        elif recent_avg < older_avg - 0.1:
            return "declining"
        else:
            return "stable"


# Example usage with enhanced functionality
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize systems
    config_manager = ConfigManager()
    neural_messaging.start()
    system_health.start()
    
    # Initialize the enhanced NeuralMetacognitionEngine
    nme_module = NeuralMetacognitionEngine(config_manager)
    nme_module.activate()

    print("\n--- Testing enhanced metacognition with QEV feedback ---")
    
    # Simulate some decisions with varying quality
    test_decisions = [
        {"id": "d1", "confidence": 0.9, "quality": 0.95, "outcome_quality": 0.9, "timestamp": time.time()},
        {"id": "d2", "confidence": 0.85, "quality": 0.9, "outcome_quality": 0.8, "timestamp": time.time()},
        {"id": "d3", "confidence": 0.95, "quality": 0.7, "outcome_quality": 0.6, "timestamp": time.time()},  # Overconfident
    ]
    
    result = nme_module.process(test_decisions)
    print(f"Introspection result: {len(result['introspection_report'].get('detected_biases', []))} biases detected")
    print(f"QEV integration score: {result['qev_integration'].get('integration_score', 0):.3f}")
    
    # Simulate QEV feedback
    nme_module._handle_message(type('Message', (), {
        'message_type': MessageType.VALIDATION_RESULT,
        'payload': {
            'confidence': 0.6,  # Low confidence
            'is_accurate': False,
            'adaptive_threshold': 0.9,
            'bayesian_prior': 0.85
        },
        'sender': 'QuantumEpistemicValidator'
    })())
    
    print("\n--- After QEV feedback ---")
    result2 = nme_module.process(True)  # Trigger introspection
    print(f"Dynamic introspection frequency: {result2['dynamic_parameters']['introspection_frequency']:.1f} minutes")
    print(f"Bias sensitivity: {result2['dynamic_parameters']['bias_sensitivity']:.2f}")
    
    print("\n--- Comprehensive report ---")
    comprehensive = nme_module.get_comprehensive_report()
    print(f"Effectiveness trend: {comprehensive['effectiveness_trend']}")
    
    # Cleanup
    neural_messaging.stop()
    system_health.stop()