#!/usr/bin/env python3
"""
Eye Gaze Correction System
Processes videos to redirect eye gaze toward the camera using MediaPipe Face Mesh
"""

import cv2
import mediapipe as mp
import numpy as np
import os
import argparse
from pathlib import Path


class EyeGazeCorrector:
    """Main class for eye gaze correction processing"""
    
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Eye landmark indices (MediaPipe Face Mesh)
        # Left eye: 362, 385, 387, 263, 373, 380
        # Right eye: 33, 160, 158, 133, 153, 144
        # Iris landmarks: 468-477 (left), 473-477 (right)
        self.LEFT_EYE = [362, 385, 387, 263, 373, 380]
        self.RIGHT_EYE = [33, 160, 158, 133, 153, 144]
        self.LEFT_IRIS = [468, 469, 470, 471, 472]
        self.RIGHT_IRIS = [473, 474, 475, 476, 477]
        
    def get_eye_region(self, landmarks, eye_indices, frame_shape):
        """Extract eye region coordinates"""
        h, w = frame_shape[:2]
        points = []
        for idx in eye_indices:
            landmark = landmarks[idx]
            x = int(landmark.x * w)
            y = int(landmark.y * h)
            points.append([x, y])
        return np.array(points)
    
    def get_iris_center(self, landmarks, iris_indices, frame_shape):
        """Get the center point of the iris"""
        h, w = frame_shape[:2]
        x_coords = []
        y_coords = []
        for idx in iris_indices:
            landmark = landmarks[idx]
            x_coords.append(landmark.x * w)
            y_coords.append(landmark.y * h)
        return (int(np.mean(x_coords)), int(np.mean(y_coords)))
    
    def get_eye_center(self, eye_points):
        """Calculate the center of the eye region"""
        return tuple(np.mean(eye_points, axis=0).astype(int))
    
    def calculate_gaze_offset(self, iris_center, eye_center):
        """Calculate how far the iris is from the eye center"""
        return (iris_center[0] - eye_center[0], iris_center[1] - eye_center[1])
    
    def warp_eye_region(self, frame, eye_points, iris_center, target_center, strength=0.7):
        """
        Warp the eye region to move the iris toward the target position
        strength: 0.0-1.0, how much correction to apply
        """
        # Calculate the displacement needed
        dx = (target_center[0] - iris_center[0]) * strength
        dy = (target_center[1] - iris_center[1]) * strength
        
        # Get bounding box of eye region with padding
        x, y, w, h = cv2.boundingRect(eye_points)
        padding = 10
        x = max(0, x - padding)
        y = max(0, y - padding)
        w = min(frame.shape[1] - x, w + 2 * padding)
        h = min(frame.shape[0] - y, h + 2 * padding)
        
        # Extract eye region
        eye_roi = frame[y:y+h, x:x+w].copy()
        
        if eye_roi.size == 0:
            return frame
        
        # Create mesh grid for warping
        map_x = np.zeros((h, w), dtype=np.float32)
        map_y = np.zeros((h, w), dtype=np.float32)
        
        # Calculate center relative to ROI
        iris_local = (iris_center[0] - x, iris_center[1] - y)
        
        for i in range(h):
            for j in range(w):
                # Distance from current pixel to iris center
                dist_x = j - iris_local[0]
                dist_y = i - iris_local[1]
                distance = np.sqrt(dist_x**2 + dist_y**2)
                
                # Apply displacement with falloff based on distance
                # Closer pixels move more
                max_influence_radius = max(w, h) * 0.4
                if distance < max_influence_radius:
                    factor = 1.0 - (distance / max_influence_radius)
                    factor = factor ** 2  # Quadratic falloff
                    
                    map_x[i, j] = j - dx * factor
                    map_y[i, j] = i - dy * factor
                else:
                    map_x[i, j] = j
                    map_y[i, j] = i
        
        # Apply the warp
        warped_eye = cv2.remap(eye_roi, map_x, map_y, cv2.INTER_LINEAR)
        
        # Blend warped region back into frame
        result = frame.copy()
        
        # Create smooth mask for blending
        mask = np.zeros((h, w), dtype=np.float32)
        cv2.fillConvexPoly(mask, eye_points - np.array([x, y]), 1.0)
        mask = cv2.GaussianBlur(mask, (15, 15), 5)
        mask = np.stack([mask] * 3, axis=2)
        
        # Blend
        result[y:y+h, x:x+w] = (warped_eye * mask + 
                                 result[y:y+h, x:x+w] * (1 - mask)).astype(np.uint8)
        
        return result
    
    def process_frame(self, frame, correction_strength=0.7, debug=False):
        """Process a single frame to correct eye gaze"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return frame
        
        landmarks = results.multi_face_landmarks[0].landmark
        
        # Get eye regions
        left_eye_points = self.get_eye_region(landmarks, self.LEFT_EYE, frame.shape)
        right_eye_points = self.get_eye_region(landmarks, self.RIGHT_EYE, frame.shape)
        
        # Get iris centers
        left_iris_center = self.get_iris_center(landmarks, self.LEFT_IRIS, frame.shape)
        right_iris_center = self.get_iris_center(landmarks, self.RIGHT_IRIS, frame.shape)
        
        # Get eye centers (where we want the iris to be)
        left_eye_center = self.get_eye_center(left_eye_points)
        right_eye_center = self.get_eye_center(right_eye_points)
        
        # Debug visualization
        if debug:
            # Draw eye regions
            cv2.polylines(frame, [left_eye_points], True, (0, 255, 0), 1)
            cv2.polylines(frame, [right_eye_points], True, (0, 255, 0), 1)
            # Draw iris centers (red)
            cv2.circle(frame, left_iris_center, 2, (0, 0, 255), -1)
            cv2.circle(frame, right_iris_center, 2, (0, 0, 255), -1)
            # Draw target centers (blue)
            cv2.circle(frame, left_eye_center, 2, (255, 0, 0), -1)
            cv2.circle(frame, right_eye_center, 2, (255, 0, 0), -1)
        
        # Calculate gaze offsets
        left_offset = self.calculate_gaze_offset(left_iris_center, left_eye_center)
        right_offset = self.calculate_gaze_offset(right_iris_center, right_eye_center)
        
        # Only correct if there's significant offset (not already looking at camera)
        threshold = 5  # pixels
        if abs(left_offset[0]) > threshold or abs(left_offset[1]) > threshold:
            frame = self.warp_eye_region(frame, left_eye_points, left_iris_center, 
                                        left_eye_center, correction_strength)
        
        if abs(right_offset[0]) > threshold or abs(right_offset[1]) > threshold:
            frame = self.warp_eye_region(frame, right_eye_points, right_iris_center,
                                        right_eye_center, correction_strength)
        
        return frame
    
    def process_video(self, input_path, output_path, correction_strength=0.7, 
                     debug=False, progress_callback=None):
        """Process entire video file"""
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input video not found: {input_path}")
        
        # Open video
        cap = cv2.VideoCapture(input_path)
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {input_path}")
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        print(f"📹 Video Info:")
        print(f"   Resolution: {width}x{height}")
        print(f"   FPS: {fps}")
        print(f"   Total Frames: {total_frames}")
        print(f"   Duration: {total_frames/fps:.2f} seconds")
        
        # Setup video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        if not out.isOpened():
            raise ValueError(f"Could not create output video: {output_path}")
        
        print(f"\n🔄 Processing video...")
        print(f"   Correction strength: {correction_strength}")
        print(f"   Debug mode: {debug}")
        
        frame_count = 0
        processed_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Process frame
                processed_frame = self.process_frame(frame, correction_strength, debug)
                out.write(processed_frame)
                
                frame_count += 1
                if processed_frame is not frame:  # Frame was modified
                    processed_count += 1
                
                # Progress update
                if frame_count % 30 == 0 or frame_count == total_frames:
                    progress = (frame_count / total_frames) * 100
                    print(f"   Progress: {progress:.1f}% ({frame_count}/{total_frames} frames)", end='\r')
                    
                    if progress_callback:
                        progress_callback(progress, frame_count, total_frames)
        
        finally:
            cap.release()
            out.release()
        
        print(f"\n\n✅ Processing complete!")
        print(f"   Total frames: {frame_count}")
        print(f"   Frames corrected: {processed_count}")
        print(f"   Output saved to: {output_path}")
        
        return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Eye Gaze Correction - Fix eye contact in videos",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python eye_gaze_corrector.py input.mp4 output.mp4
  
  # With custom correction strength (0.0-1.0)
  python eye_gaze_corrector.py input.mp4 output.mp4 --strength 0.8
  
  # Enable debug visualization
  python eye_gaze_corrector.py input.mp4 output.mp4 --debug
        """
    )
    
    parser.add_argument('input', type=str, help='Input video file path')
    parser.add_argument('output', type=str, help='Output video file path')
    parser.add_argument('--strength', type=float, default=0.7,
                       help='Correction strength (0.0-1.0, default: 0.7)')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug visualization (shows eye tracking)')
    
    args = parser.parse_args()
    
    # Validate strength
    if not 0.0 <= args.strength <= 1.0:
        print("❌ Error: Strength must be between 0.0 and 1.0")
        return 1
    
    # Create corrector
    print("🚀 Initializing Eye Gaze Correction System...")
    print("=" * 60)
    corrector = EyeGazeCorrector()
    
    try:
        # Process video
        corrector.process_video(
            args.input,
            args.output,
            correction_strength=args.strength,
            debug=args.debug
        )
        
        print("\n" + "=" * 60)
        print("🎉 Success! Your video has been processed.")
        print(f"📁 Output: {args.output}")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit(main())
