#!/usr/bin/env python3
"""
Problem Echo Detector
Detects recurring pattern problems through echo trail mapping and resolution effectiveness tracking.
Prevents recurring problems through pattern recognition and automated prevention protocols.
"""

import json
import yaml
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Set, Tuple
from pathlib import Path
from dataclasses import dataclass, asdict
import re
import hashlib
from collections import defaultdict, Counter

@dataclass
class EchoPattern:
    """Pattern data for a recurring problem echo."""
    echo_id: str
    problem_signature: str
    occurrences: int
    first_detected: str
    last_occurrence: str
    echo_trail: List[Dict]  # Phase sequence of the recurring pattern
    context_signatures: List[str]
    resolution_attempts: List[Dict]
    resolution_effectiveness: float
    echo_status: str  # "active", "managed", "resolved", "chronic"
    prevention_protocol: str

@dataclass 
class EchoDetectionResult:
    """Result of echo detection analysis."""
    analysis_timestamp: str
    new_echoes_detected: List[str]
    updated_echoes: List[str]
    resolved_echoes: List[str] 
    chronic_echoes: List[str]
    total_echoes_tracked: int
    system_echo_health: str

class ProblemEchoDetector:
    """
    Advanced recurring problem detection using echo trail analysis.
    
    Features:
    - Pattern signature generation for problem identification
    - Echo trail mapping with phase sequence analysis
    - Resolution effectiveness tracking with confidence scoring
    - Prevention protocol generation and validation
    - Integration with YAML learning system for pattern storage
    """
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize the problem echo detector."""
        self.config = self._load_config(config_path)
        self.echo_registry: Dict[str, EchoPattern] = {}
        self.pattern_signatures: Dict[str, str] = {}
        self.context_patterns = defaultdict(list)
        
        # Load existing echo registry
        self._load_echo_registry()
    
    def _load_config(self, config_path: Optional[str] = None) -> Dict:
        """Load configuration for echo detection."""
        default_config = {
            "min_occurrences_for_echo": 3,
            "echo_detection_window_days": 30,
            "pattern_similarity_threshold": 0.75,
            "resolution_effectiveness_threshold": 0.70,
            "chronic_echo_threshold": 7,
            "context_signature_length": 32,
            "echo_trail_max_phases": 10,
            "prevention_protocol_required": True
        }
        
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                user_config = yaml.safe_load(f)
                default_config.update(user_config)
        
        return default_config
    
    def _load_echo_registry(self):
        """Load existing echo registry from YAML learning system."""
        registry_path = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/workflows/feedback-learning/problem-echoes.yaml")
        
        if registry_path.exists():
            try:
                with open(registry_path, 'r') as f:
                    data = yaml.safe_load(f)
                    
                echo_registry = data.get("echo_registry", {})
                for echo_id, echo_data in echo_registry.items():
                    self.echo_registry[echo_id] = EchoPattern(
                        echo_id=echo_data["echo_id"],
                        problem_signature=self._generate_problem_signature(echo_data),
                        occurrences=echo_data["occurrences"],
                        first_detected=echo_data["first_detected"],
                        last_occurrence=echo_data["last_occurrence"],
                        echo_trail=echo_data.get("echo_trail", []),
                        context_signatures=echo_data.get("context_signatures", []),
                        resolution_attempts=echo_data.get("resolution_attempts", []),
                        resolution_effectiveness=echo_data.get("resolution_effectiveness", 0.0),
                        echo_status=echo_data.get("echo_status", "active"),
                        prevention_protocol=echo_data.get("prevention_protocol", "")
                    )
                    
            except Exception as e:
                print(f"Warning: Could not load echo registry - {e}")
    
    def _generate_problem_signature(self, problem_data: Dict) -> str:
        """Generate unique signature for problem pattern identification."""
        # Extract key elements for signature
        key_elements = []
        
        # Problem description/pattern keywords
        description = problem_data.get("description", "")
        pattern = problem_data.get("echo_pattern", "")
        
        # Extract significant keywords
        text_content = f"{description} {pattern}".lower()
        keywords = re.findall(r'\b\w{4,}\b', text_content)  # Words 4+ chars
        
        # Remove common words
        common_words = {"with", "that", "this", "from", "have", "been", "when", "will", "would", "could", "should"}
        significant_keywords = [w for w in keywords if w not in common_words][:5]  # Top 5
        
        key_elements.extend(significant_keywords)
        
        # Add context signatures if available
        context_sigs = problem_data.get("context_signatures", [])
        if context_sigs:
            key_elements.extend(context_sigs[:3])  # Top 3 context signatures
        
        # Add severity for differentiation
        severity = problem_data.get("severity", "unknown")
        key_elements.append(severity)
        
        # Generate hash-based signature
        signature_text = "_".join(sorted(key_elements))
        signature_hash = hashlib.md5(signature_text.encode()).hexdigest()[:16]
        
        return f"echo_{signature_hash}"
    
    def analyze_problem_for_echoes(self, 
                                 problem_description: str,
                                 context_data: Dict,
                                 historical_issues: Optional[List[Dict]] = None) -> EchoDetectionResult:
        """
        Analyze a problem to detect if it's part of a recurring echo pattern.
        
        Args:
            problem_description: Description of the current problem
            context_data: Context information (tags, domain, metadata)
            historical_issues: Optional list of historical issues to analyze
            
        Returns:
            EchoDetectionResult with detection analysis
        """
        analysis_timestamp = datetime.now().isoformat()
        
        # Generate signature for current problem
        current_signature = self._generate_problem_signature({
            "description": problem_description,
            "context_tags": context_data.get("tags", []),
            "severity": context_data.get("severity", "unknown")
        })
        
        # Check for existing echo patterns
        detected_echoes = self._detect_echo_matches(current_signature, problem_description, context_data)
        
        # Analyze historical issues if provided
        if historical_issues:
            self._analyze_historical_patterns(historical_issues)
        
        # Update echo registry
        new_echoes = []
        updated_echoes = []
        
        if detected_echoes:
            # Update existing echoes
            for echo_id in detected_echoes:
                if echo_id in self.echo_registry:
                    self._update_echo_occurrence(echo_id, problem_description, context_data)
                    updated_echoes.append(echo_id)
        else:
            # Check if this should become a new echo
            if self._should_create_new_echo(current_signature, problem_description):
                new_echo_id = self._create_new_echo(current_signature, problem_description, context_data)
                new_echoes.append(new_echo_id)
        
        # Analyze echo status changes
        resolved_echoes = self._identify_resolved_echoes()
        chronic_echoes = self._identify_chronic_echoes()
        
        # Calculate system echo health
        system_health = self._calculate_system_echo_health()
        
        return EchoDetectionResult(
            analysis_timestamp=analysis_timestamp,
            new_echoes_detected=new_echoes,
            updated_echoes=updated_echoes,
            resolved_echoes=resolved_echoes,
            chronic_echoes=chronic_echoes,
            total_echoes_tracked=len(self.echo_registry),
            system_echo_health=system_health
        )
    
    def _detect_echo_matches(self, 
                           current_signature: str,
                           problem_description: str,
                           context_data: Dict) -> List[str]:
        """Detect matches with existing echo patterns."""
        matches = []
        
        # Direct signature match
        for echo_id, echo_pattern in self.echo_registry.items():
            if echo_pattern.problem_signature == current_signature:
                matches.append(echo_id)
                continue
            
            # Context similarity match
            context_similarity = self._calculate_context_similarity(
                context_data.get("tags", []),
                echo_pattern.context_signatures
            )
            
            # Description similarity match
            description_similarity = self._calculate_description_similarity(
                problem_description,
                echo_pattern.echo_id  # Use echo_id as proxy for description patterns
            )
            
            # Combined similarity score
            combined_similarity = (context_similarity * 0.6 + description_similarity * 0.4)
            
            if combined_similarity >= self.config["pattern_similarity_threshold"]:
                matches.append(echo_id)
        
        return matches
    
    def _calculate_context_similarity(self, current_tags: List[str], echo_signatures: List[str]) -> float:
        """Calculate similarity between current context and echo context signatures."""
        if not current_tags or not echo_signatures:
            return 0.0
        
        # Convert to sets for intersection calculation
        current_set = set(current_tags)
        echo_set = set(echo_signatures)
        
        # Calculate Jaccard similarity
        intersection = len(current_set.intersection(echo_set))
        union = len(current_set.union(echo_set))
        
        return intersection / union if union > 0 else 0.0
    
    def _calculate_description_similarity(self, current_desc: str, echo_id: str) -> float:
        """Calculate description similarity using keyword overlap."""
        # Extract keywords from current description
        current_keywords = set(re.findall(r'\b\w{4,}\b', current_desc.lower()))
        
        # Extract keywords from echo_id (which contains pattern info)
        echo_keywords = set(re.findall(r'\b\w{4,}\b', echo_id.lower()))
        
        # Remove common words
        common_words = {"with", "that", "this", "from", "have", "been", "when", "will", "echo"}
        current_keywords -= common_words
        echo_keywords -= common_words
        
        if not current_keywords or not echo_keywords:
            return 0.0
        
        # Calculate keyword overlap similarity
        intersection = len(current_keywords.intersection(echo_keywords))
        union = len(current_keywords.union(echo_keywords))
        
        return intersection / union if union > 0 else 0.0
    
    def _should_create_new_echo(self, signature: str, description: str) -> bool:
        """Determine if a new echo pattern should be created."""
        # Check if similar patterns exist but haven't reached echo threshold
        similar_count = 0
        
        for echo_pattern in self.echo_registry.values():
            if self._calculate_description_similarity(description, echo_pattern.echo_id) > 0.6:
                similar_count += echo_pattern.occurrences
        
        # Create new echo if similar issues are accumulating
        return similar_count >= self.config["min_occurrences_for_echo"] - 1
    
    def _create_new_echo(self, signature: str, description: str, context_data: Dict) -> str:
        """Create a new echo pattern entry."""
        echo_id = f"new_echo_{len(self.echo_registry) + 1}_{int(datetime.now().timestamp())}"
        
        new_echo = EchoPattern(
            echo_id=echo_id,
            problem_signature=signature,
            occurrences=1,
            first_detected=datetime.now().isoformat(),
            last_occurrence=datetime.now().isoformat(),
            echo_trail=[{
                "phase": "initial_detection",
                "description": description,
                "frequency": 1
            }],
            context_signatures=context_data.get("tags", []),
            resolution_attempts=[],
            resolution_effectiveness=0.0,
            echo_status="active",
            prevention_protocol="Pattern monitoring initiated"
        )
        
        self.echo_registry[echo_id] = new_echo
        return echo_id
    
    def _update_echo_occurrence(self, echo_id: str, description: str, context_data: Dict):
        """Update an existing echo with a new occurrence."""
        if echo_id not in self.echo_registry:
            return
        
        echo_pattern = self.echo_registry[echo_id]
        
        # Update occurrence data
        echo_pattern.occurrences += 1
        echo_pattern.last_occurrence = datetime.now().isoformat()
        
        # Update context signatures
        new_tags = context_data.get("tags", [])
        for tag in new_tags:
            if tag not in echo_pattern.context_signatures:
                echo_pattern.context_signatures.append(tag)
        
        # Update echo trail
        echo_pattern.echo_trail.append({
            "phase": "recurrence_detected",
            "description": description[:100],  # Truncate for storage
            "timestamp": datetime.now().isoformat(),
            "frequency": echo_pattern.occurrences
        })
        
        # Limit echo trail size
        if len(echo_pattern.echo_trail) > self.config["echo_trail_max_phases"]:
            echo_pattern.echo_trail = echo_pattern.echo_trail[-self.config["echo_trail_max_phases"]:]
        
        # Update status based on occurrences
        if echo_pattern.occurrences >= self.config["chronic_echo_threshold"]:
            echo_pattern.echo_status = "chronic"
        elif echo_pattern.resolution_effectiveness < 0.5:
            echo_pattern.echo_status = "active"
        else:
            echo_pattern.echo_status = "managed"
    
    def add_resolution_attempt(self, 
                             echo_id: str,
                             approach: str,
                             effectiveness: float,
                             result: str,
                             evidence: Optional[str] = None) -> None:
        """Add a resolution attempt to an echo pattern."""
        if echo_id not in self.echo_registry:
            return
        
        echo_pattern = self.echo_registry[echo_id]
        
        resolution_attempt = {
            "attempt": len(echo_pattern.resolution_attempts) + 1,
            "date": datetime.now().isoformat(),
            "approach": approach,
            "effectiveness": effectiveness,
            "result": result
        }
        
        if evidence:
            resolution_attempt["evidence"] = evidence
        
        echo_pattern.resolution_attempts.append(resolution_attempt)
        
        # Update overall resolution effectiveness
        if echo_pattern.resolution_attempts:
            total_effectiveness = sum(attempt["effectiveness"] for attempt in echo_pattern.resolution_attempts)
            echo_pattern.resolution_effectiveness = total_effectiveness / len(echo_pattern.resolution_attempts)
        
        # Update status based on recent effectiveness
        recent_attempts = echo_pattern.resolution_attempts[-3:]  # Last 3 attempts
        if recent_attempts:
            recent_effectiveness = sum(attempt["effectiveness"] for attempt in recent_attempts) / len(recent_attempts)
            
            if recent_effectiveness >= 0.8:
                echo_pattern.echo_status = "resolved"
            elif recent_effectiveness >= 0.6:
                echo_pattern.echo_status = "managed"
            else:
                echo_pattern.echo_status = "active"
    
    def _analyze_historical_patterns(self, historical_issues: List[Dict]):
        """Analyze historical issues to identify echo patterns."""
        # Group similar issues by signature
        signature_groups = defaultdict(list)
        
        for issue in historical_issues:
            signature = self._generate_problem_signature(issue)
            signature_groups[signature].append(issue)
        
        # Create echo patterns for groups with sufficient occurrences
        for signature, issues in signature_groups.items():
            if len(issues) >= self.config["min_occurrences_for_echo"]:
                self._create_historical_echo(signature, issues)
    
    def _create_historical_echo(self, signature: str, issues: List[Dict]):
        """Create echo pattern from historical issue analysis."""
        if signature in [echo.problem_signature for echo in self.echo_registry.values()]:
            return  # Already exists
        
        # Sort issues by timestamp
        sorted_issues = sorted(issues, key=lambda x: x.get("timestamp", ""))
        
        echo_id = f"historical_{signature[:8]}"
        
        # Build echo trail from historical issues
        echo_trail = []
        for i, issue in enumerate(sorted_issues):
            echo_trail.append({
                "phase": f"historical_occurrence_{i+1}",
                "description": issue.get("description", "")[:100],
                "timestamp": issue.get("timestamp", ""),
                "frequency": i + 1
            })
        
        # Extract context signatures
        context_signatures = []
        for issue in issues:
            tags = issue.get("context_tags", [])
            context_signatures.extend(tags)
        context_signatures = list(set(context_signatures))  # Remove duplicates
        
        historical_echo = EchoPattern(
            echo_id=echo_id,
            problem_signature=signature,
            occurrences=len(issues),
            first_detected=sorted_issues[0].get("timestamp", datetime.now().isoformat()),
            last_occurrence=sorted_issues[-1].get("timestamp", datetime.now().isoformat()),
            echo_trail=echo_trail,
            context_signatures=context_signatures,
            resolution_attempts=[],
            resolution_effectiveness=0.0,
            echo_status="historical_analysis",
            prevention_protocol="Historical pattern identified - monitoring activated"
        )
        
        self.echo_registry[echo_id] = historical_echo
    
    def _identify_resolved_echoes(self) -> List[str]:
        """Identify echoes that have been resolved."""
        resolved = []
        cutoff_date = datetime.now() - timedelta(days=self.config["echo_detection_window_days"])
        
        for echo_id, echo_pattern in self.echo_registry.items():
            # Check if no recent occurrences and good resolution effectiveness
            last_occurrence = datetime.fromisoformat(echo_pattern.last_occurrence.replace('Z', '+00:00')).replace(tzinfo=None)
            
            if (last_occurrence < cutoff_date and 
                echo_pattern.resolution_effectiveness >= self.config["resolution_effectiveness_threshold"]):
                echo_pattern.echo_status = "resolved"
                resolved.append(echo_id)
        
        return resolved
    
    def _identify_chronic_echoes(self) -> List[str]:
        """Identify chronic echo patterns that resist resolution."""
        chronic = []
        
        for echo_id, echo_pattern in self.echo_registry.items():
            if (echo_pattern.occurrences >= self.config["chronic_echo_threshold"] and
                echo_pattern.resolution_effectiveness < 0.5):
                echo_pattern.echo_status = "chronic"
                chronic.append(echo_id)
        
        return chronic
    
    def _calculate_system_echo_health(self) -> str:
        """Calculate overall system echo health."""
        if not self.echo_registry:
            return "unknown"
        
        total_echoes = len(self.echo_registry)
        resolved_count = sum(1 for echo in self.echo_registry.values() if echo.echo_status == "resolved")
        chronic_count = sum(1 for echo in self.echo_registry.values() if echo.echo_status == "chronic")
        managed_count = sum(1 for echo in self.echo_registry.values() if echo.echo_status == "managed")
        
        resolved_ratio = resolved_count / total_echoes
        chronic_ratio = chronic_count / total_echoes
        
        if chronic_ratio >= 0.3:
            return "critical"
        elif chronic_ratio >= 0.15:
            return "poor"
        elif resolved_ratio >= 0.7:
            return "excellent"
        elif resolved_ratio >= 0.5:
            return "good"
        else:
            return "fair"
    
    def get_echo_summary_report(self) -> Dict:
        """Generate comprehensive echo summary report."""
        # Categorize echoes by status
        status_counts = Counter(echo.echo_status for echo in self.echo_registry.values())
        
        # Get most problematic echoes
        chronic_echoes = [
            {
                "echo_id": echo.echo_id,
                "occurrences": echo.occurrences,
                "resolution_effectiveness": echo.resolution_effectiveness,
                "last_occurrence": echo.last_occurrence
            }
            for echo in self.echo_registry.values()
            if echo.echo_status == "chronic"
        ]
        chronic_echoes.sort(key=lambda x: x["occurrences"], reverse=True)
        
        # Get recent activity
        recent_cutoff = datetime.now() - timedelta(days=7)
        recent_echoes = [
            echo.echo_id for echo in self.echo_registry.values()
            if datetime.fromisoformat(echo.last_occurrence.replace('Z', '+00:00')).replace(tzinfo=None) > recent_cutoff
        ]
        
        return {
            "report_timestamp": datetime.now().isoformat(),
            "system_echo_health": self._calculate_system_echo_health(),
            "total_echoes_tracked": len(self.echo_registry),
            "status_distribution": dict(status_counts),
            "chronic_echoes": chronic_echoes[:5],  # Top 5 most problematic
            "recent_activity": {
                "echoes_with_recent_activity": len(recent_echoes),
                "echo_ids": recent_echoes
            },
            "prevention_recommendations": self._generate_prevention_recommendations()
        }
    
    def _generate_prevention_recommendations(self) -> List[str]:
        """Generate recommendations for echo prevention."""
        recommendations = []
        
        # Analyze chronic patterns
        chronic_echoes = [echo for echo in self.echo_registry.values() if echo.echo_status == "chronic"]
        
        if chronic_echoes:
            recommendations.append("Focus on resolving chronic echo patterns - they indicate systemic issues")
            
            # Common context analysis
            common_contexts = Counter()
            for echo in chronic_echoes:
                for context in echo.context_signatures:
                    common_contexts[context] += 1
            
            most_common = common_contexts.most_common(3)
            if most_common:
                recommendations.append(f"Address common contexts in chronic echoes: {', '.join([ctx for ctx, _ in most_common])}")
        
        # Resolution effectiveness analysis
        low_effectiveness_echoes = [echo for echo in self.echo_registry.values() if echo.resolution_effectiveness < 0.5]
        
        if len(low_effectiveness_echoes) > len(self.echo_registry) * 0.3:
            recommendations.append("Review resolution approaches - many echoes have low effectiveness scores")
        
        # General recommendations
        recommendations.extend([
            "Implement systematic prevention protocols for identified echo patterns",
            "Regular echo pattern analysis to catch new patterns early",
            "Focus on root cause analysis rather than symptom treatment"
        ])
        
        return recommendations
    
    def export_echo_registry(self, output_path: str) -> None:
        """Export complete echo registry to file."""
        export_data = {
            "export_timestamp": datetime.now().isoformat(),
            "echo_detector_version": "1.0",
            "configuration": self.config,
            "echo_registry": {
                echo_id: {
                    "echo_id": echo.echo_id,
                    "problem_signature": echo.problem_signature,
                    "occurrences": echo.occurrences,
                    "first_detected": echo.first_detected,
                    "last_occurrence": echo.last_occurrence,
                    "echo_trail": echo.echo_trail,
                    "context_signatures": echo.context_signatures,
                    "resolution_attempts": echo.resolution_attempts,
                    "resolution_effectiveness": echo.resolution_effectiveness,
                    "echo_status": echo.echo_status,
                    "prevention_protocol": echo.prevention_protocol
                }
                for echo_id, echo in self.echo_registry.items()
            },
            "summary_report": self.get_echo_summary_report()
        }
        
        with open(output_path, 'w') as f:
            yaml.dump(export_data, f, default_flow_style=False)


def main():
    """Example usage of the Problem Echo Detector."""
    
    # Initialize detector
    detector = ProblemEchoDetector()
    
    # Example problem analysis
    problem_description = "Task completion verification failing - presenting completed tasks as pending"
    context_data = {
        "tags": ["task-completion", "verification", "file-system-mismatch"],
        "severity": "critical",
        "domain": "task_management"
    }
    
    # Analyze for echoes
    result = detector.analyze_problem_for_echoes(problem_description, context_data)
    
    print("Echo Detection Results:")
    print(f"New echoes detected: {result.new_echoes_detected}")
    print(f"Updated echoes: {result.updated_echoes}")
    print(f"Total echoes tracked: {result.total_echoes_tracked}")
    print(f"System echo health: {result.system_echo_health}")
    
    # Add a resolution attempt
    if result.updated_echoes:
        detector.add_resolution_attempt(
            result.updated_echoes[0],
            "Systematic verification protocol implementation",
            0.85,
            "Improved accuracy with automated file system verification",
            "Problem echo tracking YAML system implementation"
        )
    
    # Get summary report
    summary = detector.get_echo_summary_report()
    print(f"\nEcho Summary:")
    print(f"System Health: {summary['system_echo_health']}")
    print(f"Status Distribution: {summary['status_distribution']}")
    
    if summary['prevention_recommendations']:
        print(f"Recommendations: {summary['prevention_recommendations'][:2]}")


if __name__ == "__main__":
    main()