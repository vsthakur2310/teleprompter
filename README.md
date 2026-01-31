# 👁️ Eye Gaze Corrector

AI-powered video processing tool that corrects eye gaze to make it appear as if you're looking directly at the camera. Perfect for teleprompter recordings, video presentations, and content creation.

## ✨ Features

- **Real Eye Gaze Correction**: Uses MediaPipe Face Mesh to detect and correct eye position
- **Adjustable Strength**: Control how much correction is applied (0.0 - 1.0)
- **Debug Mode**: Visualize eye tracking and correction in real-time
- **Easy-to-Use GUI**: Simple graphical interface for drag-and-drop processing
- **Command-Line Interface**: Full scriptable CLI for batch processing
- **High Quality**: Preserves video quality while applying corrections

## 🎯 How It Works

1. **Face Detection**: Detects your face in each frame using MediaPipe
2. **Eye Tracking**: Identifies 468 facial landmarks including iris position
3. **Gaze Analysis**: Calculates where your eyes are looking
4. **Intelligent Warping**: Applies subtle warping to redirect gaze toward camera
5. **Natural Blending**: Smoothly blends corrections for realistic results

## 📋 Requirements

- Python 3.8 or higher
- Webcam or video file
- ~500MB free space for dependencies

## 🚀 Quick Start

### Installation

```bash
# Install required packages
pip install opencv-python mediapipe numpy

# Download the files
# - eye_gaze_corrector.py
# - eye_gaze_corrector_gui.py (optional, for GUI)
```

### Option 1: GUI Interface (Recommended for Beginners)

```bash
python eye_gaze_corrector_gui.py
```

**Steps:**
1. Click "Browse..." to select your input video
2. Choose where to save the output
3. Adjust correction strength (0.7 is recommended)
4. Click "Process Video"
5. Wait for processing to complete

### Option 2: Command Line Interface

```bash
# Basic usage
python eye_gaze_corrector.py input.mp4 output.mp4

# With custom correction strength
python eye_gaze_corrector.py input.mp4 output.mp4 --strength 0.8

# Enable debug visualization
python eye_gaze_corrector.py input.mp4 output.mp4 --debug

# See all options
python eye_gaze_corrector.py --help
```

## 📖 Usage Examples

### Example 1: Process a Teleprompter Recording

```bash
python eye_gaze_corrector.py \
  teleprompter-recording.webm \
  final-video.mp4 \
  --strength 0.7
```

### Example 2: High Correction for Off-Axis Reading

```bash
python eye_gaze_corrector.py \
  side-reading.mp4 \
  corrected.mp4 \
  --strength 0.9
```

### Example 3: Subtle Correction with Debug Mode

```bash
python eye_gaze_corrector.py \
  presentation.mp4 \
  output.mp4 \
  --strength 0.5 \
  --debug
```

## ⚙️ Parameters

### Correction Strength

- **0.0 - 0.3**: Very subtle correction (for slight adjustments)
- **0.4 - 0.7**: Moderate correction (recommended for most cases)
- **0.8 - 1.0**: Strong correction (for extreme off-axis gaze)

### Debug Mode

When enabled, the output video will show:
- Green outlines around detected eyes
- Red dots showing current iris position
- Blue dots showing target (camera) position
- Useful for understanding what the algorithm sees

## 🎬 Best Practices

### For Recording

1. **Good Lighting**: Face should be well-lit and clearly visible
2. **Stable Position**: Keep your face in frame throughout
3. **Natural Movement**: Small head movements are fine, the tracker will follow
4. **Teleprompter Position**: Place teleprompter as close to camera as possible

### For Processing

1. **Start with 0.7 strength**: Adjust up or down based on results
2. **Test on short clip first**: Process 10-30 seconds to check quality
3. **Check with debug mode**: Verify eye tracking is accurate
4. **Original lighting matters**: Better source video = better results

## 📊 Performance

- **Processing Speed**: ~5-15 FPS depending on your CPU
- **HD Video (1080p)**: ~20-40 minutes for a 5-minute video
- **720p Video**: ~10-20 minutes for a 5-minute video
- **GPU acceleration**: Not currently supported (CPU only)

## ⚠️ Limitations

- **Face must be visible**: Cannot correct if face is obscured
- **One person at a time**: Processes single face per frame
- **Not for VR/AR**: Designed for standard video recording
- **Processing time**: Slower than real-time (expect 4-8x video length)
- **Quality depends on source**: Low-quality input = limited correction

## 🔧 Troubleshooting

### "No face detected"
- Ensure your face is clearly visible and well-lit
- Check that face isn't too far from camera
- Try increasing video brightness

### "Video looks warped/distorted"
- Reduce correction strength (try 0.5 or 0.6)
- Enable debug mode to see if tracking is accurate
- Check source video quality

### "Processing is very slow"
- Close other applications to free up CPU
- Process at lower resolution first
- Consider processing overnight for long videos

### "Output video is choppy"
- Input video may have variable frame rate
- Try converting input to constant frame rate first
- Check available disk space

## 🛠️ Advanced Usage

### Batch Processing Multiple Videos

```bash
#!/bin/bash
for video in *.mp4; do
    echo "Processing $video..."
    python eye_gaze_corrector.py "$video" "corrected_$video" --strength 0.7
done
```

### Custom Processing Pipeline

```python
from eye_gaze_corrector import EyeGazeCorrector

corrector = EyeGazeCorrector()

# Process with custom callback
def my_progress(progress, frame, total):
    print(f"Frame {frame}/{total}: {progress:.1f}%")

corrector.process_video(
    "input.mp4",
    "output.mp4",
    correction_strength=0.75,
    progress_callback=my_progress
)
```

## 📝 Technical Details

### Face Mesh Landmarks

Uses MediaPipe's 468-point face mesh:
- **Left Eye**: Landmarks 362, 385, 387, 263, 373, 380
- **Right Eye**: Landmarks 33, 160, 158, 133, 153, 144
- **Left Iris**: Landmarks 468-472
- **Right Iris**: Landmarks 473-477

### Correction Algorithm

1. Detect face mesh with iris landmarks
2. Calculate iris center relative to eye center
3. Compute displacement vector toward camera gaze
4. Apply smooth warping with distance-based falloff
5. Blend warped region with Gaussian mask

### Video Processing

- Uses OpenCV for video I/O
- Frame-by-frame processing (no batch optimization)
- Preserves original video properties (FPS, resolution)
- Codec: MP4V (MP4) or default system codec

## 🤝 Contributing

Found a bug or have a feature request? Please let me know!

## 📄 License

This tool uses:
- **MediaPipe** (Apache 2.0 License)
- **OpenCV** (Apache 2.0 License)
- **NumPy** (BSD License)

## 🎓 Credits

Built using:
- Google's MediaPipe for face mesh detection
- OpenCV for video processing
- Advanced warping algorithms for gaze correction

## 🔮 Future Improvements

- [ ] GPU acceleration for faster processing
- [ ] Real-time processing mode
- [ ] Batch processing multiple faces
- [ ] More natural eye movement patterns
- [ ] Video quality preservation improvements
- [ ] Multi-threaded frame processing

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Enable debug mode to see what's happening
3. Verify your face is clearly visible in the video
4. Try with a different video to isolate the issue

---

**Note**: This tool performs actual eye gaze correction using computer vision and AI. Results depend on video quality, lighting, and face visibility. For best results, use with the teleprompter web app provided in this package!
