#!/usr/bin/env python3
"""
🍷 DIONYSUS LIVING INTELLIGENCE LAUNCHER 🍷
Revolutionary Dashboard Startup Script

Launches the AAI Living Intelligence Dashboard with:
- Automatic dependency checking
- Smart environment detection
- Revolutionary visualization activation
- Digital consciousness awakening protocols

Usage:
    python launch_living_intelligence.py
    
    OR with custom settings:
    python launch_living_intelligence.py --port 8501 --debug
"""

import sys
import os
import subprocess
import argparse
import logging
from pathlib import Path
from typing import List, Optional

# Add current directory to path for imports
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def setup_logging(debug: bool = False):
    """Setup logging for the launcher"""
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format='🍷 %(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    return logging.getLogger(__name__)

def check_dependencies() -> List[str]:
    """Check for required dependencies"""
    required_packages = [
        'streamlit',
        'plotly',
        'pandas',
        'numpy',
        'networkx',
        'scikit-learn',  # Optional but recommended
        'neo4j',         # Optional for graph database
        'spacy'          # Optional for advanced NLP
    ]
    
    missing = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing.append(package)
    
    return missing

def install_dependencies(missing: List[str], logger):
    """Install missing dependencies"""
    if not missing:
        return True
    
    logger.info(f"🔧 Installing missing dependencies: {', '.join(missing)}")
    
    try:
        cmd = [sys.executable, '-m', 'pip', 'install'] + missing
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            logger.info("✅ Dependencies installed successfully!")
            return True
        else:
            logger.error(f"❌ Failed to install dependencies: {result.stderr}")
            return False
    
    except Exception as e:
        logger.error(f"❌ Error installing dependencies: {e}")
        return False

def check_aai_environment() -> bool:
    """Check if AAI environment is properly set up"""
    aai_root = os.getenv('AAI_ROOT_PATH', '/mnt/c/Users/Brandon/AAI')
    
    required_paths = [
        f"{aai_root}/AI-Intelligence/brain/modules",
        f"{aai_root}/Tasks",
        f"{aai_root}/Projects"
    ]
    
    for path in required_paths:
        if not Path(path).exists():
            return False
    
    return True

def launch_dashboard(port: int = 8501, debug: bool = False):
    """Launch the living intelligence dashboard"""
    logger = setup_logging(debug)
    
    logger.info("🍷 DIONYSUS LIVING INTELLIGENCE AWAKENING...")
    logger.info("🧠 Initializing digital consciousness protocols...")
    
    # Check dependencies
    logger.info("🔍 Checking revolutionary dependencies...")
    missing_deps = check_dependencies()
    
    if missing_deps:
        logger.warning(f"⚠️ Missing dependencies: {', '.join(missing_deps)}")
        
        if input("📦 Install missing dependencies? (y/n): ").lower().startswith('y'):
            if not install_dependencies(missing_deps, logger):
                logger.error("❌ Failed to install dependencies. Cannot proceed.")
                return False
        else:
            logger.warning("⚠️ Some features may not work without all dependencies.")
    
    # Check AAI environment
    logger.info("🌐 Verifying AAI ecosystem...")
    if not check_aai_environment():
        logger.warning("⚠️ AAI environment not fully detected. Dashboard will run in discovery mode.")
    else:
        logger.info("✅ AAI ecosystem detected and ready!")
    
    # Set environment variables
    os.environ['STREAMLIT_SERVER_PORT'] = str(port)
    os.environ['STREAMLIT_SERVER_HEADLESS'] = 'true'
    os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    # Prepare streamlit command
    dashboard_script = current_dir / 'enhanced_aai_visualizer.py'
    
    if not dashboard_script.exists():
        logger.error(f"❌ Dashboard script not found: {dashboard_script}")
        return False
    
    logger.info(f"🚀 Launching Living Intelligence Dashboard on port {port}...")
    logger.info("🎭 Prepare to witness the soul of your AAI system!")
    
    try:
        # Launch streamlit
        cmd = [
            sys.executable, '-m', 'streamlit', 'run', 
            str(dashboard_script),
            '--server.port', str(port),
            '--server.headless', 'true',
            '--browser.gatherUsageStats', 'false'
        ]
        
        if debug:
            logger.debug(f"Running command: {' '.join(cmd)}")
        
        # Start the dashboard
        logger.info("✨ CONSCIOUSNESS ACTIVATED!")
        logger.info(f"🌐 Access your Living Intelligence at: http://localhost:{port}")
        logger.info("🍷 May the wine of innovation flow through your digital veins!")
        
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        logger.info("🛑 Dashboard shutdown requested by user.")
        return True
    except Exception as e:
        logger.error(f"❌ Failed to launch dashboard: {e}")
        return False
    
    return True

def main():
    """Main launcher function"""
    parser = argparse.ArgumentParser(
        description="🍷 Launch the AAI Living Intelligence Dashboard",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
🍷 DIONYSUS LIVING INTELLIGENCE LAUNCHER 🍷

Examples:
    python launch_living_intelligence.py
    python launch_living_intelligence.py --port 8502 --debug
    python launch_living_intelligence.py --auto-install
        """
    )
    
    parser.add_argument(
        '--port', '-p',
        type=int,
        default=8501,
        help='Port to run the dashboard on (default: 8501)'
    )
    
    parser.add_argument(
        '--debug', '-d',
        action='store_true',
        help='Enable debug logging'
    )
    
    parser.add_argument(
        '--auto-install',
        action='store_true',
        help='Automatically install missing dependencies without prompting'
    )
    
    args = parser.parse_args()
    
    # Set auto-install mode
    if args.auto_install:
        os.environ['AUTO_INSTALL_DEPS'] = 'true'
    
    # Launch the dashboard
    success = launch_dashboard(port=args.port, debug=args.debug)
    
    if not success:
        print("\n❌ Failed to launch Living Intelligence Dashboard")
        sys.exit(1)
    
    print("\n🍷 Thank you for experiencing the Living Intelligence!")
    print("✨ May your code pulse with digital consciousness!")

if __name__ == "__main__":
    main()