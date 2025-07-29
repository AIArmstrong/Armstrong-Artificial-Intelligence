"""
Analysis Layer - Comprehensive System Analysis

This layer contains modules responsible for:
- Code quality and security analysis
- Performance and architecture assessment
- Multi-agent analysis coordination
- Analysis result synthesis and reporting

Modules:
- unified_analysis_engine: Comprehensive analysis system
"""

from .unified_analysis_engine import (
    UnifiedAnalysisEngine,
    get_analysis_engine,
    analyze_target,
    AnalysisFocus,
    AnalysisDepth,
    AnalysisSession,
    AnalysisTask
)

__all__ = [
    'UnifiedAnalysisEngine',
    'get_analysis_engine',
    'analyze_target',
    'AnalysisFocus',
    'AnalysisDepth', 
    'AnalysisSession',
    'AnalysisTask'
]