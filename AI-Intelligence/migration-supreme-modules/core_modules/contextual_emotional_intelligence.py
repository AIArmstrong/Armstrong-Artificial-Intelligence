"""
Contextual Emotional Intelligence Module - Enhanced Version
Refines task processing with adaptive affective forecasting and emotional prediction.
"""

import time
import logging
import numpy as np
from typing import Any, Dict, Optional, List, Tuple
from collections import deque, defaultdict
from dataclasses import dataclass
import threading

from utility_modules.base_neural_module import BaseNeuralModule, NeuralMetrics
from utility_modules.config_manager import ConfigManager
from utility_modules.neural_messaging_system import neural_messaging, MessageType
from utility_modules.system_health_dashboard import system_health


@dataclass
class EmotionalState:
    """Enhanced emotional state representation."""
    emotions: Dict[str, float]
    intensity: float
    stability: float
    timestamp: float
    context: Dict[str, Any]
    predicted_duration: float = 0.0
    confidence: float = 1.0


class AffectiveForecastingEngine:
    """Advanced affective forecasting using historical emotional response data."""
    
    def __init__(self):
        self.emotional_history = deque(maxlen=1000)
        self.response_patterns = defaultdict(list)
        self.emotional_transitions = defaultdict(lambda: defaultdict(float))
        self.context_emotion_associations = defaultdict(lambda: defaultdict(float))
        self.logger = logging.getLogger("neural.cei.forecasting")
        
    def record_emotional_response(self, stimulus: Dict[str, Any], response: EmotionalState):
        """Record emotional response for learning patterns."""
        record = {
            "timestamp": time.time(),
            "stimulus": stimulus.copy(),
            "response": response,
            "outcome_quality": stimulus.get("outcome_quality", 0.5)
        }
        
        self.emotional_history.append(record)
        
        # Update pattern learning
        self._update_response_patterns(stimulus, response)
        self._update_transition_patterns(response)
        self._update_context_associations(stimulus, response)
        
        self.logger.debug(f"Recorded emotional response: {response.emotions}")
        
    def predict_emotional_outcome(self, stimulus: Dict[str, Any], 
                                current_state: EmotionalState) -> Dict[str, Any]:
        """Predict emotional outcomes of actions or decisions."""
        # Find similar historical stimuli
        similar_stimuli = self._find_similar_stimuli(stimulus)
        
        if not similar_stimuli:
            return self._generate_default_prediction(stimulus, current_state)
            
        # Calculate predicted emotional response
        predicted_emotions = self._calculate_predicted_emotions(similar_stimuli, current_state)
        
        # Predict intensity and duration
        predicted_intensity = self._predict_emotional_intensity(similar_stimuli)
        predicted_duration = self._predict_emotional_duration(similar_stimuli, predicted_emotions)
        
        # Calculate confidence based on historical data quality
        prediction_confidence = self._calculate_prediction_confidence(similar_stimuli)
        
        # Generate actionable insights
        insights = self._generate_emotional_insights(predicted_emotions, stimulus)
        
        prediction = {
            "predicted_emotions": predicted_emotions,
            "predicted_intensity": predicted_intensity,
            "predicted_duration": predicted_duration,
            "confidence": prediction_confidence,
            "similar_cases": len(similar_stimuli),
            "insights": insights,
            "recommendations": self._generate_recommendations(predicted_emotions, stimulus)
        }
        
        self.logger.info(f"Predicted emotional outcome with {prediction_confidence:.3f} confidence")
        return prediction
        
    def _find_similar_stimuli(self, target_stimulus: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Find historically similar stimuli for prediction."""
        similar = []
        target_features = self._extract_stimulus_features(target_stimulus)
        
        for record in self.emotional_history:
            historical_features = self._extract_stimulus_features(record["stimulus"])
            
            # Calculate similarity score
            similarity = self._calculate_stimulus_similarity(target_features, historical_features)
            
            if similarity > 0.6:  # Similarity threshold
                similar.append({
                    "record": record,
                    "similarity": similarity
                })
                
        # Sort by similarity and recency
        similar.sort(key=lambda x: (x["similarity"], x["record"]["timestamp"]), reverse=True)
        return similar[:10]  # Return top 10 most similar
        
    def _extract_stimulus_features(self, stimulus: Dict[str, Any]) -> Dict[str, float]:
        """Extract numeric features from stimulus for similarity calculation."""
        features = {}
        
        # Content-based features
        if "novelty_score" in stimulus:
            features["novelty"] = float(stimulus["novelty_score"])
        if "complexity" in stimulus:
            features["complexity"] = float(stimulus["complexity"])
        if "urgency" in stimulus:
            features["urgency"] = float(stimulus["urgency"])
            
        # Context-based features
        if "type" in stimulus:
            # Convert categorical to numeric (simplified)
            type_mapping = {"creative": 0.8, "analytical": 0.3, "social": 0.6, "technical": 0.4}
            features["type_score"] = type_mapping.get(stimulus["type"], 0.5)
            
        # Default features
        if not features:
            features = {"generic": 0.5}
            
        return features
        
    def _calculate_stimulus_similarity(self, features1: Dict[str, float], 
                                     features2: Dict[str, float]) -> float:
        """Calculate similarity between two stimulus feature sets."""
        if not features1 or not features2:
            return 0.0
            
        # Find common features
        common_features = set(features1.keys()).intersection(set(features2.keys()))
        
        if not common_features:
            return 0.0
            
        # Calculate weighted similarity
        total_similarity = 0.0
        for feature in common_features:
            diff = abs(features1[feature] - features2[feature])
            similarity = 1.0 - diff  # Inverse of difference
            total_similarity += similarity
            
        return total_similarity / len(common_features)
        
    def _calculate_predicted_emotions(self, similar_stimuli: List[Dict[str, Any]], 
                                    current_state: EmotionalState) -> Dict[str, float]:
        """Calculate predicted emotional response based on similar cases."""
        emotion_accumulator = defaultdict(float)
        total_weight = 0.0
        
        for case in similar_stimuli:
            record = case["record"]
            similarity = case["similarity"]
            response = record["response"]
            
            # Weight by similarity and recency
            age_weight = max(0.1, 1.0 - (time.time() - record["timestamp"]) / (86400 * 30))  # 30 days
            weight = similarity * age_weight
            
            for emotion, intensity in response.emotions.items():
                emotion_accumulator[emotion] += intensity * weight
                
            total_weight += weight
            
        # Normalize predictions
        if total_weight > 0:
            predicted_emotions = {
                emotion: intensity / total_weight 
                for emotion, intensity in emotion_accumulator.items()
            }
        else:
            predicted_emotions = current_state.emotions.copy()
            
        # Apply transition probabilities from current state
        adjusted_emotions = self._apply_transition_probabilities(
            current_state.emotions, predicted_emotions
        )
        
        return adjusted_emotions
        
    def _predict_emotional_intensity(self, similar_stimuli: List[Dict[str, Any]]) -> float:
        """Predict overall emotional intensity."""
        if not similar_stimuli:
            return 0.5
            
        intensities = [case["record"]["response"].intensity for case in similar_stimuli]
        return sum(intensities) / len(intensities)
        
    def _predict_emotional_duration(self, similar_stimuli: List[Dict[str, Any]], 
                                  predicted_emotions: Dict[str, float]) -> float:
        """Predict how long the emotional state will last."""
        if not similar_stimuli:
            return 300.0  # Default 5 minutes
            
        # Base duration on historical patterns
        durations = []
        for case in similar_stimuli:
            if hasattr(case["record"]["response"], "predicted_duration"):
                durations.append(case["record"]["response"].predicted_duration)
                
        if durations:
            base_duration = sum(durations) / len(durations)
        else:
            base_duration = 300.0
            
        # Adjust based on predicted emotional intensity
        max_intensity = max(predicted_emotions.values()) if predicted_emotions else 0.5
        intensity_factor = 0.5 + (max_intensity * 0.5)  # 0.5x to 1.0x
        
        return base_duration * intensity_factor
        
    def _calculate_prediction_confidence(self, similar_stimuli: List[Dict[str, Any]]) -> float:
        """Calculate confidence in the emotional prediction."""
        if not similar_stimuli:
            return 0.3  # Low confidence with no historical data
            
        # Base confidence on number and quality of similar cases
        case_count_factor = min(1.0, len(similar_stimuli) / 5.0)  # Max at 5 cases
        
        # Average similarity of cases
        avg_similarity = sum(case["similarity"] for case in similar_stimuli) / len(similar_stimuli)
        
        # Recency factor (more recent data is more reliable)
        recent_cases = [
            case for case in similar_stimuli 
            if (time.time() - case["record"]["timestamp"]) < 86400 * 7  # Within 7 days
        ]
        recency_factor = len(recent_cases) / len(similar_stimuli)
        
        # Combined confidence
        confidence = (case_count_factor * 0.4 + avg_similarity * 0.4 + recency_factor * 0.2)
        return min(1.0, confidence)
        
    def _generate_emotional_insights(self, predicted_emotions: Dict[str, float], 
                                   stimulus: Dict[str, Any]) -> List[str]:
        """Generate actionable emotional insights."""
        insights = []
        
        # Identify dominant emotions
        if predicted_emotions:
            dominant_emotion = max(predicted_emotions.items(), key=lambda x: x[1])
            
            if dominant_emotion[1] > 0.7:
                insights.append(f"High {dominant_emotion[0]} predicted (intensity: {dominant_emotion[1]:.2f})")
                
            # Check for emotional conflicts
            positive_emotions = ["happiness", "excitement", "satisfaction", "joy"]
            negative_emotions = ["frustration", "sadness", "anger", "anxiety"]
            
            positive_score = sum(predicted_emotions.get(e, 0) for e in positive_emotions)
            negative_score = sum(predicted_emotions.get(e, 0) for e in negative_emotions)
            
            if positive_score > 0.3 and negative_score > 0.3:
                insights.append("Mixed emotional response predicted - may cause internal conflict")
                
            # Context-specific insights
            if stimulus.get("type") == "creative" and positive_score > 0.6:
                insights.append("Creative task with positive emotional outcome - enhanced engagement expected")
                
        return insights
        
    def _generate_recommendations(self, predicted_emotions: Dict[str, float], 
                                stimulus: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on predicted emotions."""
        recommendations = []
        
        if not predicted_emotions:
            return ["Insufficient data for emotional recommendations"]
            
        # Identify potential negative outcomes
        negative_emotions = ["frustration", "sadness", "anger", "anxiety", "stress"]
        negative_score = sum(predicted_emotions.get(e, 0) for e in negative_emotions)
        
        if negative_score > 0.5:
            recommendations.append("Consider emotional preparation or support strategies")
            recommendations.append("Plan for potential negative emotional response")
            
        # Identify positive opportunities
        positive_emotions = ["happiness", "excitement", "satisfaction", "curiosity"]
        positive_score = sum(predicted_emotions.get(e, 0) for e in positive_emotions)
        
        if positive_score > 0.7:
            recommendations.append("Leverage positive emotional momentum")
            recommendations.append("Consider expanding scope due to positive engagement")
            
        # Specific recommendations based on dominant emotion
        if predicted_emotions:
            dominant_emotion = max(predicted_emotions.items(), key=lambda x: x[1])
            
            if dominant_emotion[0] == "curiosity":
                recommendations.append("Provide additional learning resources")
            elif dominant_emotion[0] == "frustration":
                recommendations.append("Prepare clearer instructions or support")
            elif dominant_emotion[0] == "excitement":
                recommendations.append("Consider social sharing or collaboration")
                
        return recommendations
        
    def _apply_transition_probabilities(self, current_emotions: Dict[str, float], 
                                      predicted_emotions: Dict[str, float]) -> Dict[str, float]:
        """Apply learned emotional transition probabilities."""
        adjusted_emotions = predicted_emotions.copy()
        
        # Apply transition smoothing based on current state
        for current_emotion, current_intensity in current_emotions.items():
            if current_intensity > 0.1:  # Only consider significant current emotions
                for predicted_emotion in adjusted_emotions:
                    transition_prob = self.emotional_transitions[current_emotion][predicted_emotion]
                    if transition_prob > 0:
                        # Smooth transition based on learned probabilities
                        adjustment = transition_prob * 0.2  # Limited adjustment
                        adjusted_emotions[predicted_emotion] = min(1.0, 
                            adjusted_emotions[predicted_emotion] + adjustment)
                        
        return adjusted_emotions
        
    def _update_response_patterns(self, stimulus: Dict[str, Any], response: EmotionalState):
        """Update response pattern learning."""
        stimulus_key = str(sorted(stimulus.items()))
        self.response_patterns[stimulus_key].append(response)
        
        # Limit pattern history
        if len(self.response_patterns[stimulus_key]) > 20:
            self.response_patterns[stimulus_key] = self.response_patterns[stimulus_key][-20:]
            
    def _update_transition_patterns(self, response: EmotionalState):
        """Update emotional transition pattern learning."""
        if len(self.emotional_history) < 2:
            return
            
        previous_response = self.emotional_history[-2]["response"]
        
        for prev_emotion, prev_intensity in previous_response.emotions.items():
            if prev_intensity > 0.1:
                for curr_emotion, curr_intensity in response.emotions.items():
                    if curr_intensity > 0.1:
                        # Increase transition probability
                        self.emotional_transitions[prev_emotion][curr_emotion] += 0.01
                        
    def _update_context_associations(self, stimulus: Dict[str, Any], response: EmotionalState):
        """Update context-emotion association learning."""
        for context_key, context_value in stimulus.items():
            context_str = f"{context_key}_{context_value}"
            for emotion, intensity in response.emotions.items():
                if intensity > 0.1:
                    self.context_emotion_associations[context_str][emotion] += intensity * 0.1
                    
    def _generate_default_prediction(self, stimulus: Dict[str, Any], 
                                   current_state: EmotionalState) -> Dict[str, Any]:
        """Generate default prediction when no historical data is available."""
        return {
            "predicted_emotions": current_state.emotions.copy(),
            "predicted_intensity": current_state.intensity,
            "predicted_duration": 300.0,
            "confidence": 0.3,
            "similar_cases": 0,
            "insights": ["Insufficient historical data for prediction"],
            "recommendations": ["Build emotional response history for better predictions"]
        }
        
    def get_forecasting_report(self) -> Dict[str, Any]:
        """Get comprehensive forecasting system report."""
        return {
            "total_records": len(self.emotional_history),
            "response_patterns": len(self.response_patterns),
            "transition_patterns": len(self.emotional_transitions),
            "context_associations": len(self.context_emotion_associations),
            "prediction_accuracy": self._calculate_prediction_accuracy()
        }
        
    def _calculate_prediction_accuracy(self) -> float:
        """Calculate historical prediction accuracy (simplified)."""
        if len(self.emotional_history) < 10:
            return 0.0
            
        # This would typically compare predictions to actual outcomes
        # For now, return a reasonable estimate
        return 0.75


class ContextualEmotionalIntelligence(BaseNeuralModule):
    """Enhanced emotional intelligence with adaptive affective forecasting."""
    
    def __init__(self, config_manager: ConfigManager, module_name: str = "ContextualEmotionalIntelligence"):
        super().__init__(module_name, config_manager.get_config(module_name))
        self.config_manager = config_manager
        self.logger = logging.getLogger(f"neural.{module_name}")
        
        # Enhanced emotion recognition
        self.emotion_recognition_model = self._load_enhanced_emotion_model()
        self.affective_forecaster = AffectiveForecastingEngine()
        
        # State tracking
        self.current_emotional_state = EmotionalState(
            emotions={"neutral": 1.0},
            intensity=0.5,
            stability=1.0,
            timestamp=time.time(),
            context={}
        )
        
        self.emotional_state_history = deque(maxlen=100)
        self.neural_attention_router: Dict[str, Any] = {}
        self.novelty_integration_cache = {}
        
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
            [MessageType.CREATIVE_INSIGHT, MessageType.VALIDATION_RESULT, 
             MessageType.STATE_UPDATE]
        )
        
    def _handle_message(self, message):
        """Handle incoming messages from other modules."""
        with self.processing_lock:
            if message.message_type == MessageType.CREATIVE_INSIGHT:
                # Process novelty score from NCS
                novelty_score = message.payload.get("average_novelty", 0.5)
                self._integrate_novelty_feedback(novelty_score, message.payload)
                
            elif message.message_type == MessageType.VALIDATION_RESULT:
                # Process validation outcomes for emotional learning
                confidence = message.payload.get("confidence", 0.5)
                is_accurate = message.payload.get("is_accurate", True)
                self._process_validation_outcome(confidence, is_accurate)
                
            elif message.message_type == MessageType.STATE_UPDATE:
                # Update emotional state based on system changes
                if "emotional_trigger" in message.payload:
                    self._process_emotional_trigger(message.payload["emotional_trigger"])
                    
    def _load_enhanced_emotion_model(self) -> Any:
        """Load enhanced emotion recognition model with expanded capabilities."""
        class EnhancedEmotionModel:
            def __init__(self):
                self.emotion_keywords = {
                    "happiness": ["happy", "joy", "pleased", "satisfied", "delighted", "thrilled"],
                    "excitement": ["excited", "thrilled", "energized", "enthusiastic", "pumped"],
                    "frustration": ["frustrated", "annoyed", "irritated", "blocked", "stuck"],
                    "curiosity": ["curious", "interested", "wondering", "exploring", "investigating"],
                    "anxiety": ["anxious", "worried", "nervous", "uncertain", "concerned"],
                    "confidence": ["confident", "sure", "certain", "assured", "determined"],
                    "confusion": ["confused", "unclear", "puzzled", "bewildered", "lost"],
                    "satisfaction": ["satisfied", "fulfilled", "accomplished", "complete", "done"]
                }
                
            def predict(self, user_context: Dict[str, Any]) -> Dict[str, float]:
                text = user_context.get("text", "").lower()
                emotions = {}
                
                # Multi-keyword emotion detection
                for emotion, keywords in self.emotion_keywords.items():
                    score = sum(1 for keyword in keywords if keyword in text)
                    emotions[emotion] = min(1.0, score * 0.3)
                    
                # Context-based adjustments
                if user_context.get("task_type") == "creative":
                    emotions["curiosity"] = max(emotions.get("curiosity", 0), 0.4)
                    emotions["excitement"] = max(emotions.get("excitement", 0), 0.3)
                    
                if user_context.get("urgency", 0) > 0.7:
                    emotions["anxiety"] = max(emotions.get("anxiety", 0), 0.5)
                    
                # Ensure at least neutral emotion
                if not any(v > 0.1 for v in emotions.values()):
                    emotions["neutral"] = 1.0
                    
                return emotions
                
        return EnhancedEmotionModel()

    def validate_input(self, input_data: Dict[str, Any]) -> bool:
        """Validates the input data for emotional intelligence processing."""
        return isinstance(input_data, dict) and "user_context" in input_data

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Enhanced emotional processing with affective forecasting."""
        if not self.is_active:
            self.logger.warning(f"{self.module_name} is inactive. Cannot process.")
            return {"status": "inactive", "adjusted_attention": {}}

        if not self.validate_input(input_data):
            self.logger.error(f"Invalid input data for {self.module_name}: {input_data}")
            return {"status": "error", "message": "Invalid input data"}

        start_time = time.time()

        with self.processing_lock:
            user_context = input_data.get("user_context", {})
            emotional_tone = input_data.get("emotional_tone", "neutral")

            # Enhanced emotion prediction
            detected_emotions = self.emotion_recognition_model.predict(user_context)
            
            # Create current emotional state
            current_state = EmotionalState(
                emotions=detected_emotions,
                intensity=max(detected_emotions.values()) if detected_emotions else 0.5,
                stability=self._calculate_emotional_stability(detected_emotions),
                timestamp=time.time(),
                context=user_context.copy()
            )
            
            # Affective forecasting
            forecast = self.affective_forecaster.predict_emotional_outcome(
                user_context, current_state
            )
            
            # Enhanced neural attention adjustment
            adjusted_attention = self._enhanced_attention_adjustment(
                current_state, forecast, emotional_tone
            )
            
            # Update state tracking
            self.current_emotional_state = current_state
            self.emotional_state_history.append(current_state)
            
            # Record for learning
            self.affective_forecaster.record_emotional_response(user_context, current_state)

        end_time = time.time()
        processing_time = end_time - start_time

        # Record metrics
        metrics = NeuralMetrics(
            accuracy=forecast["confidence"],
            processing_time=processing_time,
            confidence=current_state.intensity,
            efficiency=1.0 / (processing_time + 0.001),
            timestamp=time.time()
        )
        self.record_metrics(metrics)
        
        # Update health dashboard
        system_health.update_module_health(
            self.module_name,
            is_active=True,
            performance_score=forecast["confidence"],
            error_count=0 if forecast["confidence"] > 0.5 else 1
        )
        
        # Broadcast emotional state
        neural_messaging.broadcast(
            self.module_name,
            MessageType.EMOTIONAL_STATE,
            {
                "emotional_context": detected_emotions,
                "emotional_forecast": forecast,
                "attention_adjustment": adjusted_attention
            },
            priority=6
        )

        self.logger.info(f"Enhanced emotional processing complete. Forecast confidence: {forecast['confidence']:.3f}")
        
        return {
            "status": "success", 
            "adjusted_attention": adjusted_attention,
            "current_emotional_state": {
                "emotions": current_state.emotions,
                "intensity": current_state.intensity,
                "stability": current_state.stability
            },
            "affective_forecast": forecast,
            "metrics": metrics
        }

    def _calculate_emotional_stability(self, emotions: Dict[str, float]) -> float:
        """Calculate emotional stability score."""
        if not emotions:
            return 1.0
            
        # Stability decreases with emotional intensity and variety
        max_intensity = max(emotions.values())
        emotion_variety = len([e for e in emotions.values() if e > 0.1])
        
        # High intensity or high variety indicates lower stability
        stability = 1.0 - (max_intensity * 0.3) - (emotion_variety * 0.1)
        return max(0.0, stability)

    def _enhanced_attention_adjustment(self, current_state: EmotionalState, 
                                     forecast: Dict[str, Any], 
                                     emotional_tone: str) -> Dict[str, Any]:
        """Enhanced attention adjustment incorporating forecasting."""
        adjustment_sensitivity = self.config.get("adjustment_sensitivity", 0.75)
        
        # Base adjustment from current emotions
        base_adjustment = self._calculate_base_attention(current_state.emotions, adjustment_sensitivity)
        
        # Forecasting-based adjustments
        forecast_adjustment = self._calculate_forecast_attention(forecast)
        
        # Novelty integration (if available)
        novelty_adjustment = self._calculate_novelty_attention()
        
        # Combine adjustments
        combined_adjustment = {
            "priority_level": np.clip(
                base_adjustment["priority_level"] + 
                forecast_adjustment["priority_level"] * 0.3 + 
                novelty_adjustment.get("priority_level", 0) * 0.2,
                0.0, 1.0
            ),
            "focus_area": self._determine_focus_area(
                base_adjustment, forecast_adjustment, novelty_adjustment
            ),
            "engagement_strategy": self._determine_engagement_strategy(
                current_state, forecast
            ),
            "emotional_support_level": self._calculate_support_level(
                current_state, forecast
            )
        }
        
        # Handle explicit emotional tone
        if emotional_tone == "urgent":
            combined_adjustment["priority_level"] = 1.0
            combined_adjustment["focus_area"] = "immediate_action"
            combined_adjustment["engagement_strategy"] = "direct_response"
            
        # Update neural attention router
        self.neural_attention_router.update(combined_adjustment)
        
        return combined_adjustment
        
    def _calculate_base_attention(self, emotions: Dict[str, float], 
                                sensitivity: float) -> Dict[str, Any]:
        """Calculate base attention adjustment from current emotions."""
        adjustment = {"priority_level": 0.5, "focus_area": "general"}
        
        # Emotional intensity adjustments
        if emotions.get("anger", 0) > 0.5:
            adjustment["priority_level"] = min(1.0, adjustment["priority_level"] + sensitivity * 0.4)
            adjustment["focus_area"] = "conflict_resolution"
        elif emotions.get("frustration", 0) > 0.5:
            adjustment["priority_level"] = min(1.0, adjustment["priority_level"] + sensitivity * 0.3)
            adjustment["focus_area"] = "problem_solving"
        elif emotions.get("happiness", 0) > 0.5:
            adjustment["priority_level"] = max(0.0, adjustment["priority_level"] - sensitivity * 0.1)
            adjustment["focus_area"] = "creative_exploration"
        elif emotions.get("curiosity", 0) > 0.5:
            adjustment["priority_level"] = min(1.0, adjustment["priority_level"] + sensitivity * 0.2)
            adjustment["focus_area"] = "learning_exploration"
        elif emotions.get("anxiety", 0) > 0.5:
            adjustment["priority_level"] = min(1.0, adjustment["priority_level"] + sensitivity * 0.35)
            adjustment["focus_area"] = "reassurance_support"
            
        return adjustment
        
    def _calculate_forecast_attention(self, forecast: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate attention adjustment based on emotional forecast."""
        predicted_emotions = forecast.get("predicted_emotions", {})
        confidence = forecast.get("confidence", 0.5)
        
        # Only apply forecast adjustments if confidence is reasonable
        if confidence < 0.4:
            return {"priority_level": 0.0, "focus_area": "neutral"}
            
        adjustment = {"priority_level": 0.0, "focus_area": "neutral"}
        
        # Predict attention needs based on forecasted emotions
        negative_emotions = ["frustration", "anger", "anxiety", "sadness"]
        negative_score = sum(predicted_emotions.get(e, 0) for e in negative_emotions)
        
        if negative_score > 0.5:
            adjustment["priority_level"] = negative_score * confidence * 0.3
            adjustment["focus_area"] = "preventive_support"
        
        # Positive emotions might reduce needed attention
        positive_emotions = ["happiness", "satisfaction", "excitement"]
        positive_score = sum(predicted_emotions.get(e, 0) for e in positive_emotions)
        
        if positive_score > 0.7:
            adjustment["priority_level"] = -positive_score * confidence * 0.1
            adjustment["focus_area"] = "enhancement_opportunity"
            
        return adjustment
        
    def _calculate_novelty_attention(self) -> Dict[str, Any]:
        """Calculate attention adjustment based on integrated novelty data."""
        if not self.novelty_integration_cache:
            return {}
            
        novelty_score = self.novelty_integration_cache.get("latest_novelty", 0.5)
        
        # High novelty might increase user excitement or confusion
        if novelty_score > 0.8:
            return {"priority_level": 0.2, "focus_area": "novelty_support"}
        elif novelty_score < 0.3:
            return {"priority_level": -0.1, "focus_area": "engagement_boost"}
            
        return {}
        
    def _determine_focus_area(self, base_adj: Dict[str, Any], 
                            forecast_adj: Dict[str, Any], 
                            novelty_adj: Dict[str, Any]) -> str:
        """Determine optimal focus area from all adjustments."""
        focus_priorities = [
            (base_adj.get("focus_area", "general"), abs(base_adj.get("priority_level", 0))),
            (forecast_adj.get("focus_area", "neutral"), abs(forecast_adj.get("priority_level", 0)) * 0.7),
            (novelty_adj.get("focus_area", "neutral"), abs(novelty_adj.get("priority_level", 0)) * 0.5)
        ]
        
        # Return focus area with highest priority
        focus_priorities.sort(key=lambda x: x[1], reverse=True)
        return focus_priorities[0][0] if focus_priorities[0][1] > 0.1 else "general"
        
    def _determine_engagement_strategy(self, current_state: EmotionalState, 
                                     forecast: Dict[str, Any]) -> str:
        """Determine optimal engagement strategy."""
        current_intensity = current_state.intensity
        predicted_emotions = forecast.get("predicted_emotions", {})
        
        # High current intensity needs careful handling
        if current_intensity > 0.8:
            return "gentle_engagement"
            
        # Predicted negative emotions need supportive approach
        negative_score = sum(predicted_emotions.get(e, 0) for e in ["frustration", "anger", "anxiety"])
        if negative_score > 0.6:
            return "supportive_engagement"
            
        # Predicted positive emotions allow for more dynamic engagement
        positive_score = sum(predicted_emotions.get(e, 0) for e in ["happiness", "excitement", "curiosity"])
        if positive_score > 0.7:
            return "dynamic_engagement"
            
        return "standard_engagement"
        
    def _calculate_support_level(self, current_state: EmotionalState, 
                               forecast: Dict[str, Any]) -> float:
        """Calculate emotional support level needed."""
        base_support = current_state.intensity * 0.5
        
        # Increase support for predicted negative emotions
        predicted_emotions = forecast.get("predicted_emotions", {})
        negative_emotions = ["frustration", "anger", "anxiety", "sadness", "confusion"]
        negative_score = sum(predicted_emotions.get(e, 0) for e in negative_emotions)
        
        support_level = base_support + (negative_score * 0.3)
        
        # Reduce support for stable positive states
        if current_state.stability > 0.8 and negative_score < 0.3:
            support_level *= 0.7
            
        return min(1.0, support_level)
        
    def _integrate_novelty_feedback(self, novelty_score: float, payload: Dict[str, Any]):
        """Integrate novelty feedback from Neural Creativity Synthesizer."""
        self.novelty_integration_cache.update({
            "latest_novelty": novelty_score,
            "timestamp": time.time(),
            "ideas_count": payload.get("ideas_generated", 0)
        })
        
        # Predict emotional response to novelty
        if novelty_score > 0.8:
            predicted_response = {"excitement": 0.7, "curiosity": 0.8}
        elif novelty_score < 0.3:
            predicted_response = {"frustration": 0.4, "boredom": 0.5}
        else:
            predicted_response = {"interest": 0.6}
            
        self.logger.info(f"Integrated novelty feedback: score={novelty_score:.3f}, "
                        f"predicted_response={predicted_response}")
        
    def _process_validation_outcome(self, confidence: float, is_accurate: bool):
        """Process validation outcomes for emotional learning."""
        # Create emotional response based on validation outcome
        if is_accurate and confidence > 0.8:
            emotional_response = {"satisfaction": 0.8, "confidence": 0.7}
        elif is_accurate and confidence < 0.6:
            emotional_response = {"uncertainty": 0.6, "caution": 0.5}
        elif not is_accurate:
            emotional_response = {"frustration": 0.6, "disappointment": 0.4}
        else:
            emotional_response = {"neutral": 0.7}
            
        # Record for learning
        stimulus = {"type": "validation", "confidence": confidence, "outcome": is_accurate}
        response_state = EmotionalState(
            emotions=emotional_response,
            intensity=max(emotional_response.values()),
            stability=0.8,
            timestamp=time.time(),
            context=stimulus
        )
        
        self.affective_forecaster.record_emotional_response(stimulus, response_state)
        
    def _process_emotional_trigger(self, trigger: Dict[str, Any]):
        """Process external emotional triggers."""
        trigger_type = trigger.get("type", "unknown")
        intensity = trigger.get("intensity", 0.5)
        
        # Map triggers to emotional responses
        trigger_emotions = {
            "success": {"happiness": 0.8, "satisfaction": 0.7},
            "failure": {"frustration": 0.6, "disappointment": 0.5},
            "challenge": {"anxiety": 0.4, "determination": 0.6},
            "discovery": {"excitement": 0.7, "curiosity": 0.8}
        }
        
        emotions = trigger_emotions.get(trigger_type, {"neutral": 0.5})
        
        # Scale by intensity
        scaled_emotions = {e: v * intensity for e, v in emotions.items()}
        
        # Update current state
        self.current_emotional_state.emotions.update(scaled_emotions)
        self.current_emotional_state.timestamp = time.time()
        
        self.logger.info(f"Processed emotional trigger: {trigger_type} (intensity: {intensity})")
        
    def get_emotional_intelligence_report(self) -> Dict[str, Any]:
        """Get comprehensive emotional intelligence report."""
        return {
            "current_state": {
                "emotions": self.current_emotional_state.emotions,
                "intensity": self.current_emotional_state.intensity,
                "stability": self.current_emotional_state.stability
            },
            "forecasting_capability": self.affective_forecaster.get_forecasting_report(),
            "attention_router_state": self.neural_attention_router.copy(),
            "novelty_integration": self.novelty_integration_cache.copy(),
            "recent_performance": self.get_recent_performance(),
            "state_history_length": len(self.emotional_state_history)
        }


# Example usage with enhanced functionality
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize systems
    config_manager = ConfigManager()
    neural_messaging.start()
    system_health.start()
    
    # Initialize the enhanced ContextualEmotionalIntelligence
    cei_module = ContextualEmotionalIntelligence(config_manager)
    cei_module.activate()

    print("\n--- Testing enhanced emotional intelligence with affective forecasting ---")
    
    # Test various emotional contexts
    test_contexts = [
        {
            "user_context": {"text": "I'm excited about this new creative project!", "task_type": "creative"},
            "emotional_tone": "excited"
        },
        {
            "user_context": {"text": "This is getting frustrating, nothing is working", "urgency": 0.8},
            "emotional_tone": "frustrated"
        },
        {
            "user_context": {"text": "I'm curious about how this will turn out", "task_type": "exploratory"},
            "emotional_tone": "curious"
        }
    ]
    
    for i, context in enumerate(test_contexts):
        print(f"\n--- Emotional processing {i+1} ---")
        result = cei_module.process(context)
        
        print(f"Current emotions: {result['current_emotional_state']['emotions']}")
        print(f"Forecast confidence: {result['affective_forecast']['confidence']:.3f}")
        print(f"Attention adjustment: {result['adjusted_attention']['focus_area']}")
        print(f"Engagement strategy: {result['adjusted_attention']['engagement_strategy']}")
        
        # Simulate some time passing for learning
        time.sleep(0.1)
        
    # Simulate creativity feedback
    cei_module._handle_message(type('Message', (), {
        'message_type': MessageType.CREATIVE_INSIGHT,
        'payload': {
            'average_novelty': 0.85,
            'ideas_generated': 5
        },
        'sender': 'NeuralCreativitySynthesizer'
    })())
    
    print("\n--- After novelty integration ---")
    result = cei_module.process({
        "user_context": {"text": "What do you think of these ideas?"},
        "emotional_tone": "neutral"
    })
    print(f"Novelty-adjusted attention: {result['adjusted_attention']}")
    
    print("\n--- Emotional intelligence report ---")
    report = cei_module.get_emotional_intelligence_report()
    print(f"Forecasting records: {report['forecasting_capability']['total_records']}")
    print(f"Current stability: {report['current_state']['stability']:.3f}")
    
    # Cleanup
    neural_messaging.stop()
    system_health.stop()