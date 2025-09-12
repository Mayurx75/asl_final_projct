#!/usr/bin/env python3
"""
Fixed ASL Recognition Launcher
This script runs the fixed ASL recognition system with correct preprocessing.
"""

import os
import sys

def main():
    """Launch the fixed ASL recognition system"""
    print("🚀 Fixed ASL Recognition System")
    print("=" * 50)
    print("This system fixes the recognition issues by:")
    print("✅ Using correct preprocessing (64x64 images)")
    print("✅ Matching training data exactly")
    print("✅ Lowered confidence threshold for better detection")
    print("✅ Larger ROI for better hand capture")
    print("✅ Improved word formation logic")
    print("=" * 50)
    
    # Check if fixed script exists
    fixed_script = "src/fixed_enhanced_asl.py"
    if not os.path.exists(fixed_script):
        print("❌ Fixed script not found!")
        print("Please ensure src/fixed_enhanced_asl.py exists")
        return
    
    # Run the fixed ASL recognition
    try:
        print("🎯 Starting Fixed ASL Recognition...")
        print("📝 Press 'C' to clear words, 'ESC' to quit")
        print("💡 Hold signs steady for best recognition")
        print("🔧 This version should recognize signs much better!")
        print("\n" + "="*50)
        
        # Change to src directory and run
        os.chdir('src')
        os.system('python fixed_enhanced_asl.py')
        
    except Exception as e:
        print(f"❌ Error running fixed ASL recognition: {e}")

if __name__ == "__main__":
    main()
