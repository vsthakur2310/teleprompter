# 🚀 Quick Start Guide - Eye Gaze Corrector

## What You Got

This package includes:
- ✅ **Teleprompter Web App** (eyefix-teleprompter.html) - Record videos while reading
- ✅ **Eye Gaze Correction Tool** (Python scripts) - Fix eye contact in your videos

## Step-by-Step Setup

### 1. Install Python Requirements

**Mac/Linux:**
```bash
./install.sh
```

**Windows:**
```batch
install.bat
```

**Or manually:**
```bash
pip install -r requirements.txt
```

### 2. Record a Video

Open `eyefix-teleprompter.html` in your browser:
1. Click "Start Camera"
2. Enter your script
3. Click "Start Prompter" to scroll text
4. Click "Start Recording"
5. Read your script naturally
6. Click "Stop Recording" when done
7. Download the video

### 3. Fix Eye Gaze

**Option A: Easy GUI** (Recommended)
```bash
python eye_gaze_corrector_gui.py
```
- Browse to select your video
- Choose output location  
- Adjust strength (0.7 is good)
- Click "Process Video"

**Option B: Command Line**
```bash
python eye_gaze_corrector.py input.mp4 output.mp4 --strength 0.7
```

### 4. Test Installation (Optional)

```bash
python test_system.py
```

This will:
- Check if all packages are installed
- Test your webcam
- Optionally create and process a test video

## 📝 Usage Tips

### Recording with Teleprompter
- Place monitor/tablet close to camera
- Use good lighting
- Keep face clearly visible
- Natural reading speed is best

### Processing Settings
- **Strength 0.5-0.7**: Subtle, natural correction
- **Strength 0.7-0.9**: Moderate correction (recommended)
- **Strength 0.9-1.0**: Strong correction (for extreme angles)

### For Best Results
1. Start with a short test clip (30 seconds)
2. Try strength 0.7 first
3. Enable debug mode to see eye tracking
4. Adjust strength based on results

## ⚡ Quick Commands

```bash
# Process with recommended settings
python eye_gaze_corrector.py video.mp4 fixed.mp4

# Higher correction for off-angle reading
python eye_gaze_corrector.py video.mp4 fixed.mp4 --strength 0.9

# See eye tracking (debug mode)
python eye_gaze_corrector.py video.mp4 fixed.mp4 --debug

# GUI (easiest)
python eye_gaze_corrector_gui.py
```

## 🆘 Troubleshooting

**"No module named cv2"**
→ Run: `pip install opencv-python`

**"No module named mediapipe"**
→ Run: `pip install mediapipe`

**Camera not working in web app**
→ Download HTML file and open locally

**Processing is slow**
→ Normal! Expect 4-8x video length for processing

**No face detected**
→ Ensure face is clearly visible and well-lit

## 📊 What to Expect

**Processing Time:**
- 5 min video = 20-40 min processing
- 720p faster than 1080p
- Depends on your CPU speed

**Quality:**
- Input quality matters most
- Better lighting = better results
- Works best on single person videos

## 📚 Full Documentation

See `README.md` for complete documentation including:
- Advanced usage
- Batch processing
- Technical details
- Troubleshooting guide

## 🎯 Workflow

```
1. Open teleprompter.html → Record video
2. Run eye_gaze_corrector_gui.py → Select video
3. Wait for processing → Get corrected video
4. Done! Perfect eye contact ✓
```

---

**Need Help?** Check README.md for detailed troubleshooting and advanced options.
