#!/usr/bin/env python3
"""
Enhanced ASL Recognition Launcher
This script runs the enhanced ASL recognition system that prints exactly what you sign.
"""

import os
import sys

def main():
    """Launch the enhanced ASL recognition system"""
    print("🚀 Enhanced ASL Recognition System")
    print("=" * 50)
    print("This system will:")
    print("✅ Print exactly what hand gestures you show")
    print("✅ Form words automatically from letters")
    print("✅ Display one word at a time")
    print("✅ Show real-time confidence and feedback")
    print("=" * 50)
    
    # Check if enhanced script exists
    enhanced_script = "src/enhanced_realtime_asl.py"
    if not os.path.exists(enhanced_script):
        print("❌ Enhanced script not found!")
        print("Please ensure src/enhanced_realtime_asl.py exists")
        return
    
    # Run the enhanced ASL recognition
    try:
        print("🎯 Starting Enhanced ASL Recognition...")
        print("📝 Press 'C' to clear words, 'ESC' to quit")
        print("💡 Hold signs steady for best recognition")
        print("\n" + "="*50)
        
        # Import and run the enhanced recognizer
        sys.path.append('src')
        from enhanced_realtime_asl import main as run_enhanced
        run_enhanced()
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please ensure all dependencies are installed:")
        print("pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error running enhanced ASL recognition: {e}")

if __name__ == "__main__":
    main()
