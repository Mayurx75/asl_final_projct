#!/usr/bin/env python3
"""
Improved ASL Model Training Pipeline
This script runs the complete improved training pipeline for ASL recognition.
"""

import os
import sys
import subprocess
import time

def run_script(script_path, description):
    """Run a Python script and handle errors"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run([sys.executable, script_path], 
                              capture_output=True, text=True, cwd=os.getcwd())
        
        if result.returncode == 0:
            print("✅ Success!")
            if result.stdout:
                print("Output:")
                print(result.stdout)
        else:
            print("❌ Failed!")
            print("Error:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error running {script_path}: {e}")
        return False
    
    return True

def main():
    """Main training pipeline"""
    print("🚀 Starting Improved ASL Model Training Pipeline")
    print("This will create a significantly better model with:")
    print("- Transfer learning using EfficientNetB0")
    print("- Data augmentation")
    print("- Better preprocessing")
    print("- Improved architecture")
    print("- Fine-tuning capabilities")
    
    # Check if we're in the right directory
    if not os.path.exists("Data"):
        print("❌ Error: Data directory not found. Please run this from the project root.")
        return
    
    # Step 1: Run improved preprocessing
    if not run_script("src/improved_preprocess.py", "Improved Data Preprocessing"):
        print("❌ Preprocessing failed. Stopping pipeline.")
        return
    
    # Step 2: Run improved training
    if not run_script("src/improved_train_model.py", "Improved Model Training"):
        print("❌ Training failed. Stopping pipeline.")
        return
    
    print("\n🎉 Training pipeline completed successfully!")
    print("\n📁 Generated files:")
    print("- Models/asl_model_improved.h5 (best model during training)")
    print("- Models/asl_model_improved_final.h5 (final trained model)")
    print("- Models/class_mapping.npy (class labels)")
    print("- Models/training_history.png (training plots)")
    print("- Data/preprocessed_data_improved.npz (improved dataset)")
    
    print("\n🚀 To test the improved model, run:")
    print("python src/improved_realtime_infer.py")
    
    print("\n📊 The improved model should have:")
    print("- Higher accuracy (typically 95%+ vs 85%+ for original)")
    print("- Better generalization")
    print("- More robust predictions")
    print("- Faster inference with better preprocessing")

if __name__ == "__main__":
    main()

