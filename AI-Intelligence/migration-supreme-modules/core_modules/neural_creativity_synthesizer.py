"""
Neural Creativity Synthesizer Module - Enhanced Version
Generates novel ideas with Neural Novelty Index and emotional resonance integration.
"""

from typing import Any, Dict, List, Optional, Tuple, Set
import time
import logging
import random
import hashlib
from collections import deque, defaultdict
from dataclasses import dataclass
import threading

from utility_modules.base_neural_module import BaseNeuralModule, NeuralMetrics
from utility_modules.config_manager import ConfigManager
from utility_modules.neural_messaging_system import neural_messaging, MessageType
from utility_modules.system_health_dashboard import system_health


@dataclass
class CreativeIdea:
    """Enhanced data structure for creative ideas with novelty tracking."""
    content: str
    concepts: List[str]
    novelty_score: float
    emotional_resonance: float
    feasibility_score: float
    timestamp: float
    generation_method: str
    parent_concepts: List[str]
    hash_signature: str
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "content": self.content,
            "concepts": self.concepts,
            "novelty_score": self.novelty_score,
            "emotional_resonance": self.emotional_resonance,
            "feasibility_score": self.feasibility_score,
            "timestamp": self.timestamp,
            "generation_method": self.generation_method,
            "parent_concepts": self.parent_concepts,
            "hash_signature": self.hash_signature
        }


class NoveltyIndexTracker:
    """Neural Novelty Index system for real-time novelty measurement."""
    
    def __init__(self):
        self.historical_ideas: Dict[str, CreativeIdea] = {}
        self.concept_frequency_map: Dict[str, int] = defaultdict(int)
        self.combination_patterns: Dict[Tuple[str, ...], int] = defaultdict(int)
        self.novelty_decay_factor = 0.95  # Ideas become less novel over time
        self.logger = logging.getLogger("neural.ncs.novelty")
        
    def calculate_novelty_score(self, idea_content: str, concepts: List[str]) -> float:
        """Calculate comprehensive novelty score for a creative idea."""
        # Generate unique hash for the idea
        idea_hash = hashlib.md5(idea_content.encode()).hexdigest()
        
        # Check if exact idea already exists
        if idea_hash in self.historical_ideas:
            return 0.0  # No novelty for duplicate ideas
            
        # Calculate concept novelty
        concept_novelty = self._calculate_concept_novelty(concepts)
        
        # Calculate combination novelty
        combination_novelty = self._calculate_combination_novelty(concepts)
        
        # Calculate semantic novelty (simplified - would use embeddings in real implementation)
        semantic_novelty = self._calculate_semantic_novelty(idea_content)
        
        # Calculate temporal novelty (newer concepts are more novel for short periods)
        temporal_novelty = self._calculate_temporal_novelty(concepts)
        
        # Weighted combination of novelty factors
        overall_novelty = (
            0.3 * concept_novelty +
            0.3 * combination_novelty +
            0.25 * semantic_novelty +
            0.15 * temporal_novelty
        )
        
        self.logger.debug(f"Novelty calculation: concept={concept_novelty:.3f}, "
                         f"combination={combination_novelty:.3f}, semantic={semantic_novelty:.3f}, "
                         f"temporal={temporal_novelty:.3f}, overall={overall_novelty:.3f}")
        
        return min(1.0, overall_novelty)
        
    def _calculate_concept_novelty(self, concepts: List[str]) -> float:
        """Calculate novelty based on concept frequency."""
        if not concepts:
            return 0.0
            
        total_frequency = sum(self.concept_frequency_map.get(concept, 0) for concept in concepts)
        max_possible_frequency = len(concepts) * max(self.concept_frequency_map.values(), default=1)
        
        # Lower frequency means higher novelty
        novelty = 1.0 - (total_frequency / max(max_possible_frequency, 1))
        return max(0.0, novelty)
        
    def _calculate_combination_novelty(self, concepts: List[str]) -> float:
        """Calculate novelty based on concept combinations."""
        if len(concepts) < 2:
            return 0.5  # Single concepts have moderate combination novelty
            
        # Generate all possible pairs
        combinations = []
        for i in range(len(concepts)):
            for j in range(i + 1, len(concepts)):
                combo = tuple(sorted([concepts[i], concepts[j]]))
                combinations.append(combo)
                
        # Calculate novelty based on combination frequency
        total_combo_frequency = sum(self.combination_patterns.get(combo, 0) for combo in combinations)
        
        if total_combo_frequency == 0:
            return 1.0  # Completely new combinations are highly novel
            
        max_combo_frequency = len(combinations) * max(self.combination_patterns.values(), default=1)
        novelty = 1.0 - (total_combo_frequency / max_combo_frequency)
        
        return max(0.0, novelty)
        
    def _calculate_semantic_novelty(self, idea_content: str) -> float:
        """Calculate semantic novelty (simplified implementation)."""
        # In a full implementation, this would use word embeddings or semantic similarity
        # For now, we use a simple heuristic based on content uniqueness
        
        words = set(idea_content.lower().split())
        
        # Compare with historical idea words
        historical_words = set()
        for idea in self.historical_ideas.values():
            historical_words.update(idea.content.lower().split())
            
        if not historical_words:
            return 1.0  # First idea is completely novel
            
        # Calculate word overlap
        overlap = len(words.intersection(historical_words))
        total_words = len(words)
        
        semantic_novelty = 1.0 - (overlap / max(total_words, 1))
        return max(0.0, semantic_novelty)
        
    def _calculate_temporal_novelty(self, concepts: List[str]) -> float:
        """Calculate temporal novelty based on recent concept usage."""
        current_time = time.time()
        recent_threshold = 3600  # 1 hour
        
        recent_usage_count = 0
        for idea in self.historical_ideas.values():
            if current_time - idea.timestamp < recent_threshold:
                overlap = set(concepts).intersection(set(idea.concepts))
                recent_usage_count += len(overlap)
                
        # Higher recent usage means lower temporal novelty
        temporal_novelty = 1.0 / (1.0 + recent_usage_count * 0.1)
        return temporal_novelty
        
    def register_idea(self, idea: CreativeIdea):
        """Register a new idea in the novelty tracking system."""
        self.historical_ideas[idea.hash_signature] = idea
        
        # Update concept frequencies
        for concept in idea.concepts:
            self.concept_frequency_map[concept] += 1
            
        # Update combination patterns
        for i in range(len(idea.concepts)):
            for j in range(i + 1, len(idea.concepts)):
                combo = tuple(sorted([idea.concepts[i], idea.concepts[j]]))
                self.combination_patterns[combo] += 1
                
        # Apply decay to historical novelty scores
        self._apply_novelty_decay()
        
        self.logger.info(f"Registered idea with novelty score {idea.novelty_score:.3f}")
        
    def _apply_novelty_decay(self):
        """Apply decay to novelty scores over time."""
        current_time = time.time()
        for idea in self.historical_ideas.values():
            age_hours = (current_time - idea.timestamp) / 3600
            decay = self.novelty_decay_factor ** age_hours
            idea.novelty_score *= decay
            
    def get_novelty_statistics(self) -> Dict[str, Any]:
        """Get comprehensive novelty statistics."""
        if not self.historical_ideas:
            return {"total_ideas": 0, "average_novelty": 0.0}
            
        novelty_scores = [idea.novelty_score for idea in self.historical_ideas.values()]
        return {
            "total_ideas": len(self.historical_ideas),
            "average_novelty": sum(novelty_scores) / len(novelty_scores),
            "max_novelty": max(novelty_scores),
            "min_novelty": min(novelty_scores),
            "unique_concepts": len(self.concept_frequency_map),
            "concept_combinations": len(self.combination_patterns)
        }


class EmotionalResonanceEngine:
    """Engine for calculating emotional resonance of creative ideas."""
    
    def __init__(self):
        self.emotional_context_history = deque(maxlen=100)
        self.emotion_concept_associations = defaultdict(float)
        self.logger = logging.getLogger("neural.ncs.emotion")
        
    def calculate_emotional_resonance(self, idea_content: str, concepts: List[str], 
                                    current_emotional_context: Dict[str, float] = None) -> float:
        """Calculate how emotionally resonant an idea is."""
        if not current_emotional_context:
            current_emotional_context = {"neutral": 1.0}
            
        # Content-based emotional resonance
        content_resonance = self._analyze_content_emotion(idea_content)
        
        # Concept-based emotional resonance
        concept_resonance = self._analyze_concept_emotion(concepts)
        
        # Context-based resonance
        context_resonance = self._calculate_context_resonance(current_emotional_context)
        
        # Weighted combination
        overall_resonance = (
            0.4 * content_resonance +
            0.3 * concept_resonance +
            0.3 * context_resonance
        )
        
        self.logger.debug(f"Emotional resonance: content={content_resonance:.3f}, "
                         f"concept={concept_resonance:.3f}, context={context_resonance:.3f}, "
                         f"overall={overall_resonance:.3f}")
        
        return min(1.0, overall_resonance)
        
    def _analyze_content_emotion(self, content: str) -> float:
        """Analyze emotional content of the idea text."""
        # Simplified emotional keyword analysis
        positive_words = {"amazing", "innovative", "breakthrough", "exciting", "inspiring", "revolutionary"}
        negative_words = {"difficult", "challenging", "complex", "risky", "uncertain"}
        neutral_words = {"system", "process", "method", "approach", "technique"}
        
        words = set(content.lower().split())
        
        positive_count = len(words.intersection(positive_words))
        negative_count = len(words.intersection(negative_words))
        neutral_count = len(words.intersection(neutral_words))
        
        total_emotional_words = positive_count + negative_count + neutral_count
        
        if total_emotional_words == 0:
            return 0.5  # Neutral if no emotional indicators
            
        # Calculate weighted emotional score
        emotional_score = (positive_count * 1.0 + neutral_count * 0.5) / total_emotional_words
        return emotional_score
        
    def _analyze_concept_emotion(self, concepts: List[str]) -> float:
        """Analyze emotional associations of concepts."""
        if not concepts:
            return 0.5
            
        total_emotion = sum(self.emotion_concept_associations.get(concept, 0.5) for concept in concepts)
        return total_emotion / len(concepts)
        
    def _calculate_context_resonance(self, emotional_context: Dict[str, float]) -> float:
        """Calculate resonance with current emotional context."""
        # Weight positive emotions higher for creativity
        context_weights = {
            "happiness": 1.0,
            "excitement": 1.0,
            "curiosity": 0.9,
            "neutral": 0.5,
            "frustration": 0.3,
            "sadness": 0.2,
            "anger": 0.1
        }
        
        weighted_resonance = 0.0
        total_weight = 0.0
        
        for emotion, intensity in emotional_context.items():
            weight = context_weights.get(emotion, 0.5)
            weighted_resonance += intensity * weight
            total_weight += intensity
            
        return weighted_resonance / max(total_weight, 1.0)
        
    def update_emotional_context(self, context: Dict[str, float]):
        """Update the current emotional context."""
        self.emotional_context_history.append({
            "timestamp": time.time(),
            "context": context.copy()
        })


class NeuralCreativitySynthesizer(BaseNeuralModule):
    """Enhanced creativity synthesizer with novelty tracking and emotional resonance."""
    
    def __init__(self, config_manager: ConfigManager, module_name: str = "NeuralCreativitySynthesizer"):
        super().__init__(module_name, config_manager.get_config(module_name))
        self.config_manager = config_manager
        self.logger = logging.getLogger(f"neural.{module_name}")
        
        # Enhanced knowledge base with categories
        self.knowledge_base = {
            "technology": ["artificial intelligence", "quantum computing", "blockchain", "IoT", "machine learning"],
            "science": ["neuroscience", "physics", "biology", "chemistry", "astronomy"],
            "society": ["sustainability", "healthcare", "education", "governance", "ethics"],
            "creativity": ["art", "music", "literature", "design", "innovation"]
        }
        
        # Initialize enhanced components
        self.novelty_tracker = NoveltyIndexTracker()
        self.emotion_engine = EmotionalResonanceEngine()
        self.idea_generation_history = deque(maxlen=1000)
        self.performance_metrics = {
            "total_ideas_generated": 0,
            "high_novelty_ideas": 0,
            "emotionally_resonant_ideas": 0
        }
        
        # Threading for real-time operations
        self.processing_lock = threading.Lock()
        
        # Current emotional context
        self.current_emotional_context = {"neutral": 1.0}
        
        # Register with health dashboard
        system_health.register_module(self.module_name)
        
        # Subscribe to messaging system
        self._subscribe_to_messages()
        
    def _subscribe_to_messages(self):
        """Subscribe to relevant message types."""
        neural_messaging.subscribe(
            self.module_name,
            self._handle_message,
            [MessageType.EMOTIONAL_STATE, MessageType.INTROSPECTION_REPORT, 
             MessageType.PERFORMANCE_METRIC]
        )
        
    def _handle_message(self, message):
        """Handle incoming messages from other modules."""
        with self.processing_lock:
            if message.message_type == MessageType.EMOTIONAL_STATE:
                # Update emotional context from CEI
                emotional_context = message.payload.get("emotional_context", {})
                self.current_emotional_context = emotional_context
                self.emotion_engine.update_emotional_context(emotional_context)
                self.logger.info(f"Updated emotional context: {emotional_context}")
                
            elif message.message_type == MessageType.INTROSPECTION_REPORT:
                # Adjust creativity based on metacognition insights
                if "creativity_adjustment" in message.payload:
                    adjustment = message.payload["creativity_adjustment"]
                    self._apply_creativity_adjustment(adjustment)

    def validate_input(self, input_data: Any) -> bool:
        """Validates the input data for creativity synthesis."""
        if isinstance(input_data, list):
            return all(isinstance(c, str) for c in input_data)
        return isinstance(input_data, str)

    def process(self, input_data: Any) -> Dict[str, Any]:
        """Generates novel ideas with enhanced novelty tracking and emotional resonance."""
        if not self.is_active:
            self.logger.warning(f"{self.module_name} is inactive. Cannot process.")
            return {"status": "inactive", "novel_ideas": []}

        if not self.validate_input(input_data):
            self.logger.error(f"Invalid input data for {self.module_name}: {input_data}")
            return {"status": "error", "message": "Invalid input data"}

        start_time = time.time()
        
        with self.processing_lock:
            input_concepts = [input_data] if isinstance(input_data, str) else input_data
            
            # Enhanced associative graph construction
            neural_idea_graph = self._construct_enhanced_associative_graph(input_concepts)
            self.logger.info(f"Constructed enhanced idea graph with {len(neural_idea_graph)} nodes.")

            # Generate ideas with multiple methods
            generated_ideas = self._multi_method_idea_generation(neural_idea_graph, input_concepts)
            self.logger.info(f"Generated {len(generated_ideas)} initial ideas.")

            # Calculate novelty scores for all ideas
            for idea in generated_ideas:
                idea.novelty_score = self.novelty_tracker.calculate_novelty_score(
                    idea.content, idea.concepts
                )
                idea.emotional_resonance = self.emotion_engine.calculate_emotional_resonance(
                    idea.content, idea.concepts, self.current_emotional_context
                )

            # Validate and filter ideas
            validated_ideas = self._enhanced_creativity_validation(generated_ideas)
            self.logger.info(f"Validated {len(validated_ideas)} creative ideas.")
            
            # Register validated ideas with novelty tracker
            for idea in validated_ideas:
                self.novelty_tracker.register_idea(idea)
                
            # Update performance metrics
            self._update_performance_metrics(validated_ideas)

        end_time = time.time()
        processing_time = end_time - start_time

        # Record metrics
        avg_novelty = sum(idea.novelty_score for idea in validated_ideas) / max(len(validated_ideas), 1)
        avg_resonance = sum(idea.emotional_resonance for idea in validated_ideas) / max(len(validated_ideas), 1)
        
        metrics = NeuralMetrics(
            accuracy=len(validated_ideas) / max(len(generated_ideas), 1),
            processing_time=processing_time,
            confidence=avg_novelty,
            efficiency=1.0 / (processing_time + 0.001),
            timestamp=time.time()
        )
        self.record_metrics(metrics)
        
        # Update health dashboard
        system_health.update_module_health(
            self.module_name,
            is_active=True,
            performance_score=(avg_novelty + avg_resonance) / 2,
            error_count=len(generated_ideas) - len(validated_ideas)
        )
        
        # Broadcast creative insights
        neural_messaging.broadcast(
            self.module_name,
            MessageType.CREATIVE_INSIGHT,
            {
                "ideas_generated": len(validated_ideas),
                "average_novelty": avg_novelty,
                "average_emotional_resonance": avg_resonance,
                "novelty_statistics": self.novelty_tracker.get_novelty_statistics()
            },
            priority=6
        )

        result_ideas = [idea.to_dict() for idea in validated_ideas]
        
        return {
            "status": "success", 
            "novel_ideas": result_ideas,
            "novelty_statistics": self.novelty_tracker.get_novelty_statistics(),
            "emotional_context": self.current_emotional_context,
            "performance_metrics": self.performance_metrics.copy(),
            "metrics": metrics
        }

    def _construct_enhanced_associative_graph(self, input_concepts: List[str]) -> Dict[str, List[str]]:
        """Construct enhanced associative graph with categorical knowledge."""
        graph = {}
        
        # Flatten knowledge base
        all_knowledge_concepts = []
        for category, concepts in self.knowledge_base.items():
            all_knowledge_concepts.extend(concepts)
            
        all_concepts = list(set(input_concepts + all_knowledge_concepts))
        
        for concept in all_concepts:
            graph[concept] = []
            
            # Add categorical connections
            concept_category = self._determine_concept_category(concept)
            if concept_category:
                category_concepts = self.knowledge_base[concept_category]
                graph[concept].extend([c for c in category_concepts if c != concept][:3])
                
            # Add cross-categorical connections for novelty
            other_categories = [cat for cat in self.knowledge_base.keys() if cat != concept_category]
            for other_cat in other_categories[:2]:  # Limit connections
                graph[concept].append(random.choice(self.knowledge_base[other_cat]))
                
            # Add random connections for serendipity
            random_connections = random.sample(
                [c for c in all_concepts if c != concept], 
                min(2, len(all_concepts) - 1)
            )
            graph[concept].extend(random_connections)
            
        return graph
        
    def _determine_concept_category(self, concept: str) -> Optional[str]:
        """Determine which category a concept belongs to."""
        for category, concepts in self.knowledge_base.items():
            if concept.lower() in [c.lower() for c in concepts]:
                return category
        return None

    def _multi_method_idea_generation(self, neural_idea_graph: Dict[str, List[str]], 
                                    input_concepts: List[str]) -> List[CreativeIdea]:
        """Generate ideas using multiple creative methods."""
        all_ideas = []
        num_ideas = self.config.get("idea_generation_rate", 5)
        
        # Method 1: Associative traversal
        associative_ideas = self._neural_associative_traversal(neural_idea_graph, num_ideas // 3)
        all_ideas.extend(associative_ideas)
        
        # Method 2: Conceptual blending
        blending_ideas = self._conceptual_blending(input_concepts, num_ideas // 3)
        all_ideas.extend(blending_ideas)
        
        # Method 3: Constraint-based creativity
        constraint_ideas = self._constraint_based_generation(input_concepts, num_ideas - len(all_ideas))
        all_ideas.extend(constraint_ideas)
        
        return all_ideas

    def _neural_associative_traversal(self, neural_idea_graph: Dict[str, List[str]], 
                                    num_ideas: int) -> List[CreativeIdea]:
        """Enhanced associative traversal with multiple connection types."""
        ideas = []
        nodes = list(neural_idea_graph.keys())
        
        if not nodes:
            return ideas
            
        for i in range(num_ideas):
            # Start with random concept
            start_concept = random.choice(nodes)
            
            # Traverse graph with different strategies
            if i % 3 == 0:  # Direct connection
                connected_concepts = neural_idea_graph.get(start_concept, [])
                if connected_concepts:
                    end_concept = random.choice(connected_concepts)
                    idea_content = f"Hybrid {start_concept}-{end_concept} integration system"
                    concepts = [start_concept, end_concept]
                    
            elif i % 3 == 1:  # Two-hop connection
                connected_concepts = neural_idea_graph.get(start_concept, [])
                if connected_concepts:
                    middle_concept = random.choice(connected_concepts)
                    final_concepts = neural_idea_graph.get(middle_concept, [])
                    if final_concepts:
                        end_concept = random.choice(final_concepts)
                        idea_content = f"{start_concept}-enabled {middle_concept} for {end_concept} applications"
                        concepts = [start_concept, middle_concept, end_concept]
                    else:
                        continue
                else:
                    continue
                    
            else:  # Multi-node synthesis
                selected_concepts = random.sample(nodes, min(3, len(nodes)))
                idea_content = f"Convergent {' + '.join(selected_concepts)} synthesis platform"
                concepts = selected_concepts
                
            # Create CreativeIdea object
            idea = CreativeIdea(
                content=idea_content,
                concepts=concepts,
                novelty_score=0.0,  # Will be calculated later
                emotional_resonance=0.0,  # Will be calculated later
                feasibility_score=random.uniform(0.6, 0.9),  # Simplified
                timestamp=time.time(),
                generation_method="associative_traversal",
                parent_concepts=concepts,
                hash_signature=hashlib.md5(idea_content.encode()).hexdigest()
            )
            
            ideas.append(idea)
            
        return ideas
        
    def _conceptual_blending(self, input_concepts: List[str], num_ideas: int) -> List[CreativeIdea]:
        """Generate ideas through conceptual blending."""
        ideas = []
        
        if len(input_concepts) < 2:
            # Add concepts from knowledge base if insufficient input
            additional_concepts = random.sample(
                [c for cats in self.knowledge_base.values() for c in cats], 
                min(3, num_ideas)
            )
            input_concepts.extend(additional_concepts)
            
        for i in range(num_ideas):
            # Select concepts for blending
            blend_concepts = random.sample(input_concepts, min(3, len(input_concepts)))
            
            # Create blended idea
            if len(blend_concepts) == 2:
                idea_content = f"Metamorphic {blend_concepts[0]}-{blend_concepts[1]} symbiosis"
            else:
                idea_content = f"Multi-dimensional {'+'.join(blend_concepts)} convergence framework"
                
            idea = CreativeIdea(
                content=idea_content,
                concepts=blend_concepts,
                novelty_score=0.0,
                emotional_resonance=0.0,
                feasibility_score=random.uniform(0.5, 0.8),
                timestamp=time.time(),
                generation_method="conceptual_blending",
                parent_concepts=blend_concepts,
                hash_signature=hashlib.md5(idea_content.encode()).hexdigest()
            )
            
            ideas.append(idea)
            
        return ideas
        
    def _constraint_based_generation(self, input_concepts: List[str], num_ideas: int) -> List[CreativeIdea]:
        """Generate ideas using constraint-based creativity."""
        ideas = []
        
        # Define creative constraints
        constraints = [
            "must be implementable within 5 years",
            "should solve a global challenge",
            "must integrate at least 3 different domains",
            "should be economically viable",
            "must have positive social impact"
        ]
        
        for i in range(num_ideas):
            selected_constraint = random.choice(constraints)
            base_concept = random.choice(input_concepts) if input_concepts else "innovation"
            
            idea_content = f"Constrained {base_concept} solution that {selected_constraint}"
            
            idea = CreativeIdea(
                content=idea_content,
                concepts=[base_concept, "constraint-based"],
                novelty_score=0.0,
                emotional_resonance=0.0,
                feasibility_score=random.uniform(0.7, 0.95),  # Constraint-based ideas are often more feasible
                timestamp=time.time(),
                generation_method="constraint_based",
                parent_concepts=[base_concept],
                hash_signature=hashlib.md5(idea_content.encode()).hexdigest()
            )
            
            ideas.append(idea)
            
        return ideas

    def _enhanced_creativity_validation(self, ideas: List[CreativeIdea]) -> List[CreativeIdea]:
        """Enhanced validation considering novelty, emotional resonance, and feasibility."""
        validated = []
        validation_strictness = self.config.get("validation_strictness", 0.9)
        
        for idea in ideas:
            # Multi-criteria validation
            validation_score = (
                0.4 * idea.novelty_score +
                0.3 * idea.emotional_resonance +
                0.3 * idea.feasibility_score
            )
            
            # Emotional context adjustment
            emotion_bonus = self._calculate_emotion_validation_bonus(idea)
            validation_score += emotion_bonus
            
            if validation_score >= (validation_strictness * 0.7):  # Adjusted threshold
                validated.append(idea)
                self.logger.debug(f"Idea validated: {idea.content[:50]}... (score: {validation_score:.3f})")
            else:
                self.logger.debug(f"Idea failed validation: {idea.content[:50]}... (score: {validation_score:.3f})")
                
        return validated
        
    def _calculate_emotion_validation_bonus(self, idea: CreativeIdea) -> float:
        """Calculate validation bonus based on emotional context alignment."""
        # Higher bonus for ideas that match current emotional state
        if "excitement" in self.current_emotional_context:
            if idea.emotional_resonance > 0.7:
                return 0.1  # Boost exciting ideas when user is excited
        elif "frustration" in self.current_emotional_context:
            if "solution" in idea.content.lower():
                return 0.15  # Boost solution-oriented ideas when user is frustrated
                
        return 0.0
        
    def _update_performance_metrics(self, validated_ideas: List[CreativeIdea]):
        """Update performance tracking metrics."""
        self.performance_metrics["total_ideas_generated"] += len(validated_ideas)
        
        high_novelty_count = sum(1 for idea in validated_ideas if idea.novelty_score > 0.7)
        self.performance_metrics["high_novelty_ideas"] += high_novelty_count
        
        emotionally_resonant_count = sum(1 for idea in validated_ideas if idea.emotional_resonance > 0.7)
        self.performance_metrics["emotionally_resonant_ideas"] += emotionally_resonant_count
        
        # Store in history
        self.idea_generation_history.append({
            "timestamp": time.time(),
            "ideas_count": len(validated_ideas),
            "avg_novelty": sum(idea.novelty_score for idea in validated_ideas) / max(len(validated_ideas), 1),
            "avg_resonance": sum(idea.emotional_resonance for idea in validated_ideas) / max(len(validated_ideas), 1)
        })
        
    def _apply_creativity_adjustment(self, adjustment: Dict[str, Any]):
        """Apply creativity adjustment based on metacognition feedback."""
        if adjustment.get("increase_novelty"):
            self.config["validation_strictness"] = max(0.7, self.config.get("validation_strictness", 0.9) - 0.1)
            self.logger.info("Decreased validation strictness to increase novelty")
            
        if adjustment.get("increase_feasibility"):
            self.config["validation_strictness"] = min(0.95, self.config.get("validation_strictness", 0.9) + 0.1)
            self.logger.info("Increased validation strictness to improve feasibility")
            
    def get_creativity_report(self) -> Dict[str, Any]:
        """Get comprehensive creativity and novelty report."""
        return {
            "novelty_statistics": self.novelty_tracker.get_novelty_statistics(),
            "performance_metrics": self.performance_metrics.copy(),
            "current_emotional_context": self.current_emotional_context,
            "recent_performance": self.get_recent_performance(),
            "generation_history": list(self.idea_generation_history)[-10:]
        }


# Example usage with enhanced functionality
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Initialize systems
    config_manager = ConfigManager()
    neural_messaging.start()
    system_health.start()
    
    # Initialize the enhanced NeuralCreativitySynthesizer
    ncs_module = NeuralCreativitySynthesizer(config_manager)
    ncs_module.activate()

    print("\n--- Testing enhanced creativity with novelty tracking ---")
    
    # Test with various concept combinations
    test_concepts = [
        ["AI", "sustainability", "healthcare"],
        ["quantum computing", "art", "education"], 
        ["blockchain", "neuroscience", "music"]
    ]
    
    for i, concepts in enumerate(test_concepts):
        print(f"\n--- Creative synthesis {i+1}: {concepts} ---")
        
        # Simulate emotional context
        emotional_contexts = [
            {"excitement": 0.8, "curiosity": 0.6},
            {"neutral": 0.7, "frustration": 0.3},
            {"happiness": 0.9}
        ]
        
        ncs_module.current_emotional_context = emotional_contexts[i]
        result = ncs_module.process(concepts)
        
        print(f"Generated {len(result['novel_ideas'])} ideas")
        for idea in result['novel_ideas'][:2]:  # Show first 2 ideas
            print(f"  - {idea['content']}")
            print(f"    Novelty: {idea['novelty_score']:.3f}, Resonance: {idea['emotional_resonance']:.3f}")
            
        print(f"Novelty stats: {result['novelty_statistics']}")
        
    print("\n--- Final creativity report ---")
    report = ncs_module.get_creativity_report()
    print(f"Total ideas generated: {report['performance_metrics']['total_ideas_generated']}")
    print(f"High novelty ideas: {report['performance_metrics']['high_novelty_ideas']}")
    print(f"Average novelty: {report['novelty_statistics']['average_novelty']:.3f}")
    
    # Cleanup
    neural_messaging.stop()
    system_health.stop()