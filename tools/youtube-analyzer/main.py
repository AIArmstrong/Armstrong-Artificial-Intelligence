#!/usr/bin/env python3
"""
YouTube Multi-Video Analyzer - FastAPI Application
Advanced multi-video analysis tool using OpenRouter + Gemini 2.5 Pro architecture

Based on comprehensive PRP with 95% confidence score and production-ready patterns.
Integrates with AAI Brain modules and Roman command system.
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from typing import List, Dict, Any, Optional

from fastapi import FastAPI, HTTPException, BackgroundTasks, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, HttpUrl, Field
import uvicorn

from core.multi_video_analyzer.analyzer_engine import MultiVideoAnalyzer
from core.context_synthesizer.synthesis_engine import ContextSynthesizer
from core.batch_processor.batch_coordinator import BatchProcessor
from auxiliary.aai_integration.brain_connector import AAIBrainConnector
from auxiliary.roman_integration.command_handler import RomanCommandHandler
from config.settings import get_settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Pydantic models for API
class VideoAnalysisRequest(BaseModel):
    """Request model for multi-video analysis"""
    video_urls: List[HttpUrl] = Field(..., min_items=1, max_items=50, description="YouTube video URLs to analyze")
    analysis_type: str = Field(default="comprehensive", description="Type of analysis: comprehensive, quick, vsl_focused")
    context_synthesis: bool = Field(default=True, description="Enable cross-video context synthesis")
    output_format: str = Field(default="json", description="Output format: json, markdown, pdf")
    user_prompt: Optional[str] = Field(None, description="Custom analysis prompt")

class AnalysisStatus(BaseModel):
    """Analysis status response model"""
    session_id: str
    status: str
    progress: float
    videos_processed: int
    total_videos: int
    estimated_completion: Optional[str] = None
    error_message: Optional[str] = None

class AnalysisResults(BaseModel):
    """Analysis results response model"""
    session_id: str
    status: str
    videos_analyzed: int
    processing_time: float
    cost_estimate: float
    insights: Dict[str, Any]
    cross_video_synthesis: Optional[Dict[str, Any]] = None
    export_urls: Optional[Dict[str, str]] = None

# Global instances
settings = get_settings()
analyzer = None
synthesizer = None
batch_processor = None
aai_connector = None
roman_handler = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize and cleanup application resources"""
    global analyzer, synthesizer, batch_processor, aai_connector, roman_handler
    
    logger.info("🚀 Initializing YouTube Multi-Video Analyzer")
    
    try:
        # Initialize core components
        analyzer = MultiVideoAnalyzer()
        synthesizer = ContextSynthesizer()
        batch_processor = BatchProcessor()
        aai_connector = AAIBrainConnector()
        roman_handler = RomanCommandHandler()
        
        # Verify OpenRouter connection
        await analyzer.verify_connection()
        
        # Initialize AAI Brain integration
        await aai_connector.initialize()
        
        logger.info("✅ All components initialized successfully")
        
    except Exception as e:
        logger.error(f"❌ Initialization failed: {str(e)}")
        raise
    
    yield
    
    # Cleanup
    logger.info("🔄 Shutting down YouTube Multi-Video Analyzer")
    if batch_processor:
        await batch_processor.cleanup()

# Create FastAPI application
app = FastAPI(
    title="YouTube Multi-Video Analyzer",
    description="Advanced multi-video analysis tool with cross-video context synthesis",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/", response_model=Dict[str, Any])
async def root():
    """Root endpoint with system status"""
    return {
        "service": "YouTube Multi-Video Analyzer",
        "version": "1.0.0",
        "status": "active",
        "features": [
            "Multi-video batch processing",
            "Cross-video context synthesis", 
            "OpenRouter + Gemini 2.5 Pro integration",
            "AAI Brain module integration",
            "Roman command system support"
        ],
        "documentation": "/docs"
    }

@app.post("/analyze", response_model=Dict[str, str])
async def analyze_videos(
    request: VideoAnalysisRequest,
    background_tasks: BackgroundTasks
):
    """
    Start multi-video analysis process
    
    Returns session_id for tracking progress and retrieving results
    """
    try:
        # Validate video URLs
        video_urls = [str(url) for url in request.video_urls]
        
        # Create analysis session
        session_id = await batch_processor.create_session(
            video_urls=video_urls,
            analysis_type=request.analysis_type,
            context_synthesis=request.context_synthesis,
            output_format=request.output_format,
            user_prompt=request.user_prompt
        )
        
        # Start background processing
        background_tasks.add_task(
            process_video_batch,
            session_id,
            video_urls,
            request.analysis_type,
            request.context_synthesis,
            request.user_prompt
        )
        
        logger.info(f"🎬 Started analysis session {session_id} for {len(video_urls)} videos")
        
        return {
            "session_id": session_id,
            "status": "processing",
            "message": f"Analysis started for {len(video_urls)} videos"
        }
        
    except Exception as e:
        logger.error(f"❌ Analysis request failed: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/status/{session_id}", response_model=AnalysisStatus)
async def get_analysis_status(session_id: str):
    """Get analysis progress and status"""
    try:
        status = await batch_processor.get_session_status(session_id)
        
        if not status:
            raise HTTPException(status_code=404, detail="Session not found")
        
        return AnalysisStatus(**status)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Status request failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/results/{session_id}", response_model=AnalysisResults)
async def get_analysis_results(session_id: str):
    """Get completed analysis results"""
    try:
        results = await batch_processor.get_session_results(session_id)
        
        if not results:
            raise HTTPException(status_code=404, detail="Results not found")
        
        if results["status"] != "completed":
            raise HTTPException(
                status_code=202, 
                detail=f"Analysis still {results['status']}"
            )
        
        return AnalysisResults(**results)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Results request failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/roman-command")
async def handle_roman_command(command_data: Dict[str, Any]):
    """Handle Roman command system integration"""
    try:
        result = await roman_handler.process_command(command_data)
        return result
    except Exception as e:
        logger.error(f"❌ Roman command failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Verify core components
        health_status = {
            "status": "healthy",
            "components": {
                "analyzer": analyzer is not None,
                "synthesizer": synthesizer is not None,
                "batch_processor": batch_processor is not None,
                "aai_connector": aai_connector is not None and await aai_connector.health_check(),
                "openrouter": await analyzer.health_check() if analyzer else False
            }
        }
        
        # Check if any components are unhealthy
        unhealthy = [k for k, v in health_status["components"].items() if not v]
        if unhealthy:
            health_status["status"] = "degraded"
            health_status["unhealthy_components"] = unhealthy
        
        return health_status
        
    except Exception as e:
        logger.error(f"❌ Health check failed: {str(e)}")
        return {
            "status": "unhealthy",
            "error": str(e)
        }

async def process_video_batch(
    session_id: str,
    video_urls: List[str],
    analysis_type: str,
    context_synthesis: bool,
    user_prompt: Optional[str] = None
):
    """Background task for processing video batch"""
    try:
        logger.info(f"🔍 Processing batch {session_id} with {len(video_urls)} videos")
        
        # Update status to processing
        await batch_processor.update_session_status(
            session_id, 
            "processing", 
            0.1,
            f"Starting analysis of {len(video_urls)} videos"
        )
        
        # Analyze videos in parallel
        analysis_results = await analyzer.analyze_video_batch(
            video_urls=video_urls,
            analysis_type=analysis_type,
            user_prompt=user_prompt,
            session_id=session_id
        )
        
        # Update progress
        await batch_processor.update_session_status(
            session_id,
            "synthesizing",
            0.8,
            "Performing cross-video synthesis"
        )
        
        # Perform context synthesis if enabled
        synthesis_results = None
        if context_synthesis:
            synthesis_results = await synthesizer.synthesize_cross_video_context(
                analysis_results,
                session_id
            )
        
        # Store results
        await batch_processor.store_session_results(
            session_id,
            analysis_results,
            synthesis_results
        )
        
        # Integrate with AAI Brain
        await aai_connector.store_analysis_context(
            session_id,
            analysis_results,
            synthesis_results
        )
        
        # Mark as completed
        await batch_processor.update_session_status(
            session_id,
            "completed",
            1.0,
            "Analysis completed successfully"
        )
        
        logger.info(f"✅ Completed batch analysis {session_id}")
        
    except Exception as e:
        logger.error(f"❌ Batch processing failed for {session_id}: {str(e)}")
        await batch_processor.update_session_status(
            session_id,
            "failed",
            0.0,
            f"Processing failed: {str(e)}"
        )

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )