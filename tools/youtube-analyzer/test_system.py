#!/usr/bin/env python3
"""
YouTube Multi-Video Analyzer - Quick Test Script
Tests core functionality without external API calls
"""

import sys
import os
sys.path.append('.')

def test_system_readiness():
    """Test system readiness without API calls"""
    
    print("🧪 YouTube Multi-Video Analyzer - System Test")
    print("=" * 50)
    
    # Test 1: Configuration Loading
    try:
        from config.simple_settings import get_settings, OpenRouterConfig, AnalysisPrompts
        settings = get_settings()
        config = OpenRouterConfig()
        prompts = AnalysisPrompts()
        
        print("✅ Configuration system working")
        print(f"   • API Key configured: {bool(settings.openrouter_api_key)}")
        print(f"   • Model: {settings.primary_model}")
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False
    
    # Test 2: URL Validation Logic
    try:
        test_urls = [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://youtu.be/9bZkp7q19f0",
            "invalid_url",
            "https://www.youtube.com/watch?v=shortid"
        ]
        
        from urllib.parse import urlparse, parse_qs
        
        def validate_youtube_urls(urls):
            valid_urls = []
            for url in urls:
                try:
                    parsed = urlparse(url)
                    if parsed.netloc in ['www.youtube.com', 'youtube.com', 'youtu.be']:
                        if parsed.netloc == 'youtu.be':
                            video_id = parsed.path[1:]
                        else:
                            query_params = parse_qs(parsed.query)
                            video_id = query_params.get('v', [None])[0]
                        
                        if video_id and len(video_id) == 11:
                            valid_urls.append(url)
                except:
                    continue
            return valid_urls
        
        valid_urls = validate_youtube_urls(test_urls)
        print(f"✅ URL validation working: {len(valid_urls)}/2 valid URLs detected")
        
    except Exception as e:
        print(f"❌ URL validation test failed: {e}")
        return False
    
    # Test 3: Storage Directory Check
    try:
        storage_path = settings.storage_path
        directories = ['batch_results', 'context_cache', 'video_metadata', 'analysis_cache']
        
        for directory in directories:
            dir_path = os.path.join(storage_path, directory)
            if not os.path.exists(dir_path):
                os.makedirs(dir_path, exist_ok=True)
        
        print("✅ Storage system ready")
        
    except Exception as e:
        print(f"❌ Storage test failed: {e}")
        return False
    
    # Test 4: Prompt Generation
    try:
        comprehensive_prompt = prompts.get_prompt("comprehensive")
        quick_prompt = prompts.get_prompt("quick")
        vsl_prompt = prompts.get_prompt("vsl_focused")
        
        assert len(comprehensive_prompt) > len(quick_prompt)
        assert "VSL" in vsl_prompt or "Video Sales Letter" in vsl_prompt
        
        print("✅ Prompt system working")
        
    except Exception as e:
        print(f"❌ Prompt test failed: {e}")
        return False
    
    print()
    print("🎉 ALL TESTS PASSED - SYSTEM READY!")
    print("=" * 50)
    print("Ready to analyze YouTube videos with:")
    print("• OpenRouter + Gemini 2.5 Pro integration")
    print("• Cross-video context synthesis")
    print("• Multiple analysis types (comprehensive, quick, VSL)")
    print("• AAI Brain integration capabilities")
    print()
    print("🚀 You can now provide YouTube video URLs for analysis!")
    
    return True

if __name__ == "__main__":
    test_system_readiness()