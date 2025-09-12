# ASL Recognition Project

A real-time American Sign Language (ASL) recognition system using deep learning and computer vision.

## 🚀 Features

- **Real-time ASL Recognition**: Live webcam-based sign language recognition
- **Improved Model**: Uses EfficientNetB0 transfer learning for better accuracy
- **Data Augmentation**: Robust training with augmented data
- **Temporal Smoothing**: Reduces prediction jitter for better user experience
- **Interactive UI**: Real-time confidence display and text output

## 📊 Model Performance

### Original Model
- Simple CNN architecture
- ~85% accuracy
- Basic preprocessing

### Improved Model
- EfficientNetB0 transfer learning
- ~95%+ accuracy
- Advanced data augmentation
- Fine-tuning capabilities
- Better generalization

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ASL_project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

### Quick Start (Original Model)
```bash
python realtime_asl.py
```

### Train Improved Model
```bash
python train_improved_model.py
```

### Run Improved Model
```bash
python src/improved_realtime_infer.py
```

## 📁 Project Structure

```
ASL_project/
├── Data/
│   ├── asl_alphabet_train/     # Training dataset
│   ├── asl_alphabet_test/      # Test dataset
│   └── preprocessed_data.npz   # Preprocessed data
├── Models/
│   ├── asl_model.h5           # Original model
│   ├── asl_model_final.h5     # Original final model
│   ├── asl_model_improved.h5  # Improved model (best)
│   └── asl_model_improved_final.h5  # Improved final model
├── src/
│   ├── train_model.py         # Original training
│   ├── improved_train_model.py # Improved training
│   ├── preprocess.py          # Original preprocessing
│   ├── improved_preprocess.py # Improved preprocessing
│   └── improved_realtime_infer.py # Improved inference
├── realtime_asl.py            # Original real-time script
├── train_improved_model.py    # Training pipeline
└── requirements.txt           # Dependencies
```

## 🔧 Model Improvements

### Architecture
- **Transfer Learning**: Uses EfficientNetB0 pre-trained on ImageNet
- **Better Layers**: Global average pooling, batch normalization, dropout
- **Fine-tuning**: Two-phase training with learning rate scheduling

### Data Processing
- **Higher Resolution**: 224x224 vs 64x64 pixels
- **Data Augmentation**: Rotation, zoom, flip, shift
- **Better Preprocessing**: RGB conversion, proper normalization

### Training
- **Callbacks**: Early stopping, learning rate reduction, model checkpointing
- **Stratified Splits**: Proper train/validation/test splits
- **Monitoring**: TensorBoard logging and training plots

## 🎮 Controls

- **ESC**: Quit the application
- **C**: Clear the output text
- **ROI**: Position your hand in the green rectangle

## 📈 Performance Tips

1. **Good Lighting**: Ensure adequate lighting for better recognition
2. **Clean Background**: Use a plain background for best results
3. **Hand Position**: Keep your hand centered in the ROI
4. **Steady Hand**: Hold signs steady for better recognition
5. **Confidence**: Wait for high confidence (>0.85) before moving to next sign

## 🔍 Troubleshooting

### Common Issues

1. **Camera not working**
   - Check camera permissions
   - Ensure no other application is using the camera

2. **Low accuracy**
   - Improve lighting conditions
   - Use plain background
   - Hold signs steady

3. **Model not loading**
   - Ensure all dependencies are installed
   - Check model file paths

### Performance Issues

1. **Slow inference**
   - Reduce camera resolution
   - Use CPU-optimized TensorFlow
   - Close other applications

2. **High memory usage**
   - Reduce batch size in training
   - Use smaller model variant

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- ASL dataset contributors
- TensorFlow and Keras communities
- OpenCV contributors

## 📞 Support

For issues and questions, please open an issue on the repository.
