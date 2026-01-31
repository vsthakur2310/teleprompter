#!/usr/bin/env python3
"""
Test script to verify Eye Gaze Corrector installation
Creates a simple test video with a face if webcam is available
"""

import cv2
import sys
import os


def test_imports():
    """Test if all required packages are installed"""
    print("Testing package imports...")
    
    try:
        import cv2
        print("✅ OpenCV imported successfully")
    except ImportError:
        print("❌ OpenCV not found. Run: pip install opencv-python")
        return False
    
    try:
        import mediapipe
        print("✅ MediaPipe imported successfully")
    except ImportError:
        print("❌ MediaPipe not found. Run: pip install mediapipe")
        return False
    
    try:
        import numpy
        print("✅ NumPy imported successfully")
    except ImportError:
        print("❌ NumPy not found. Run: pip install numpy")
        return False
    
    return True


def test_webcam():
    """Test if webcam is accessible"""
    print("\nTesting webcam access...")
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("⚠️  Webcam not accessible (this is okay, you can still use video files)")
        return False
    
    ret, frame = cap.read()
    cap.release()
    
    if ret:
        print("✅ Webcam is working")
        return True
    else:
        print("⚠️  Webcam detected but couldn't read frame")
        return False


def create_test_video():
    """Create a short test video from webcam"""
    print("\nCreating test video from webcam...")
    print("Look at the camera for 5 seconds...")
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Cannot access webcam")
        return None
    
    # Get webcam properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = 30
    
    # Create video writer
    output_file = "test_input.mp4"
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_file, fourcc, fps, (width, height))
    
    frames_to_record = fps * 5  # 5 seconds
    frame_count = 0
    
    print("Recording...")
    
    while frame_count < frames_to_record:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Add recording indicator
        cv2.putText(frame, f"Recording: {frame_count}/{frames_to_record}",
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        cv2.imshow('Recording Test Video - Look at camera!', frame)
        out.write(frame)
        
        frame_count += 1
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    
    if frame_count > 0:
        print(f"✅ Test video created: {output_file}")
        return output_file
    else:
        print("❌ Failed to record test video")
        return None


def test_processing(input_file):
    """Test the eye gaze correction on a video"""
    print("\nTesting eye gaze correction...")
    
    try:
        from eye_gaze_corrector import EyeGazeCorrector
        
        corrector = EyeGazeCorrector()
        output_file = "test_output.mp4"
        
        print(f"Processing {input_file}...")
        corrector.process_video(input_file, output_file, correction_strength=0.7)
        
        if os.path.exists(output_file):
            print(f"✅ Output video created: {output_file}")
            print("\nCompare the files:")
            print(f"  Input:  {input_file}")
            print(f"  Output: {output_file}")
            return True
        else:
            print("❌ Output file was not created")
            return False
            
    except Exception as e:
        print(f"❌ Error during processing: {e}")
        return False


def main():
    print("=" * 60)
    print("Eye Gaze Corrector - System Test")
    print("=" * 60)
    print()
    
    # Test imports
    if not test_imports():
        print("\n❌ Package imports failed. Please install missing packages.")
        return 1
    
    print("\n✅ All packages are installed!")
    
    # Test webcam
    webcam_available = test_webcam()
    
    # Ask user what they want to do
    print("\n" + "=" * 60)
    print("What would you like to do?")
    print("=" * 60)
    print("1. Create test video from webcam (5 seconds)")
    print("2. Test with existing video file")
    print("3. Skip testing (installation verified)")
    print()
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == "1":
        if not webcam_available:
            print("\n❌ Webcam not available. Choose option 2 instead.")
            return 1
        
        test_file = create_test_video()
        if test_file:
            proceed = input("\nProcess this test video? (y/n): ").strip().lower()
            if proceed == 'y':
                test_processing(test_file)
    
    elif choice == "2":
        video_path = input("\nEnter path to video file: ").strip()
        if os.path.exists(video_path):
            test_processing(video_path)
        else:
            print(f"❌ File not found: {video_path}")
            return 1
    
    elif choice == "3":
        print("\n✅ Installation verified! You're ready to use Eye Gaze Corrector.")
        print("\nTo process a video:")
        print("  python eye_gaze_corrector.py input.mp4 output.mp4")
        print("\nOr use the GUI:")
        print("  python eye_gaze_corrector_gui.py")
    
    else:
        print("Invalid choice")
        return 1
    
    print("\n" + "=" * 60)
    print("Test complete!")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    try:
        exit(main())
    except KeyboardInterrupt:
        print("\n\nTest cancelled by user")
        exit(1)
