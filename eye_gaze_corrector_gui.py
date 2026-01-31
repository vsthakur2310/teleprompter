#!/usr/bin/env python3
"""
Eye Gaze Corrector - GUI Interface
Easy-to-use graphical interface for video eye gaze correction
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os
from pathlib import Path
from eye_gaze_corrector import EyeGazeCorrector


class EyeGazeCorrectorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Eye Gaze Corrector")
        self.root.geometry("700x550")
        self.root.resizable(False, False)
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.correction_strength = tk.DoubleVar(value=0.7)
        self.debug_mode = tk.BooleanVar(value=False)
        self.processing = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#0a0e27", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title = tk.Label(header_frame, text="👁️ Eye Gaze Corrector",
                        font=("Helvetica", 24, "bold"),
                        bg="#0a0e27", fg="#00ff88")
        title.pack(pady=20)
        
        # Main content
        main_frame = tk.Frame(self.root, padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Input file section
        input_label = tk.Label(main_frame, text="Input Video:",
                              font=("Helvetica", 12, "bold"))
        input_label.pack(anchor=tk.W, pady=(0, 5))
        
        input_frame = tk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        input_entry = tk.Entry(input_frame, textvariable=self.input_file,
                              font=("Helvetica", 10), state="readonly")
        input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        input_btn = tk.Button(input_frame, text="Browse...",
                             command=self.browse_input,
                             font=("Helvetica", 10),
                             bg="#00ff88", fg="#0a0e27",
                             cursor="hand2", padx=20)
        input_btn.pack(side=tk.RIGHT)
        
        # Output file section
        output_label = tk.Label(main_frame, text="Output Video:",
                               font=("Helvetica", 12, "bold"))
        output_label.pack(anchor=tk.W, pady=(0, 5))
        
        output_frame = tk.Frame(main_frame)
        output_frame.pack(fill=tk.X, pady=(0, 20))
        
        output_entry = tk.Entry(output_frame, textvariable=self.output_file,
                               font=("Helvetica", 10))
        output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        output_btn = tk.Button(output_frame, text="Browse...",
                              command=self.browse_output,
                              font=("Helvetica", 10),
                              bg="#00d4ff", fg="#0a0e27",
                              cursor="hand2", padx=20)
        output_btn.pack(side=tk.RIGHT)
        
        # Settings section
        settings_label = tk.Label(main_frame, text="Settings:",
                                 font=("Helvetica", 12, "bold"))
        settings_label.pack(anchor=tk.W, pady=(10, 5))
        
        settings_frame = tk.Frame(main_frame)
        settings_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Correction strength slider
        strength_frame = tk.Frame(settings_frame)
        strength_frame.pack(fill=tk.X, pady=5)
        
        strength_label = tk.Label(strength_frame, 
                                 text="Correction Strength:",
                                 font=("Helvetica", 10))
        strength_label.pack(side=tk.LEFT)
        
        self.strength_value_label = tk.Label(strength_frame,
                                            text=f"{self.correction_strength.get():.1f}",
                                            font=("Helvetica", 10, "bold"),
                                            fg="#00ff88")
        self.strength_value_label.pack(side=tk.RIGHT)
        
        strength_slider = tk.Scale(settings_frame, from_=0.0, to=1.0,
                                  resolution=0.1, orient=tk.HORIZONTAL,
                                  variable=self.correction_strength,
                                  command=self.update_strength_label,
                                  showvalue=False, length=400)
        strength_slider.pack(fill=tk.X)
        
        strength_desc = tk.Label(settings_frame,
                                text="Lower = subtle correction | Higher = stronger correction",
                                font=("Helvetica", 8), fg="gray")
        strength_desc.pack(anchor=tk.W)
        
        # Debug mode checkbox
        debug_check = tk.Checkbutton(settings_frame, text="Enable debug mode (shows eye tracking)",
                                    variable=self.debug_mode,
                                    font=("Helvetica", 10))
        debug_check.pack(anchor=tk.W, pady=(10, 0))
        
        # Progress section
        self.progress_frame = tk.Frame(main_frame, bg="#f0f0f0",
                                      relief=tk.RIDGE, borderwidth=2)
        self.progress_frame.pack(fill=tk.X, pady=20)
        self.progress_frame.pack_forget()  # Hide initially
        
        self.progress_label = tk.Label(self.progress_frame,
                                      text="Processing...",
                                      font=("Helvetica", 10, "bold"),
                                      bg="#f0f0f0")
        self.progress_label.pack(pady=(10, 5))
        
        self.progress_bar = ttk.Progressbar(self.progress_frame,
                                          mode='determinate',
                                          length=600)
        self.progress_bar.pack(pady=(0, 5), padx=20)
        
        self.progress_text = tk.Label(self.progress_frame,
                                     text="0%",
                                     font=("Helvetica", 9),
                                     bg="#f0f0f0", fg="gray")
        self.progress_text.pack(pady=(0, 10))
        
        # Process button
        self.process_btn = tk.Button(main_frame, text="🎬 Process Video",
                                    command=self.process_video,
                                    font=("Helvetica", 14, "bold"),
                                    bg="#00ff88", fg="#0a0e27",
                                    cursor="hand2", padx=40, pady=15)
        self.process_btn.pack(pady=20)
        
        # Info text
        info_text = ("This tool uses AI to detect your face and eyes, then warps the video\n"
                    "to make it appear as if you're looking at the camera.")
        info_label = tk.Label(main_frame, text=info_text,
                            font=("Helvetica", 9), fg="gray",
                            justify=tk.CENTER)
        info_label.pack()
        
    def update_strength_label(self, value):
        self.strength_value_label.config(text=f"{float(value):.1f}")
        
    def browse_input(self):
        filename = filedialog.askopenfilename(
            title="Select Input Video",
            filetypes=[
                ("Video files", "*.mp4 *.avi *.mov *.webm *.mkv"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.input_file.set(filename)
            
            # Auto-suggest output filename
            if not self.output_file.get():
                path = Path(filename)
                output_name = f"{path.stem}_eyefix{path.suffix}"
                output_path = path.parent / output_name
                self.output_file.set(str(output_path))
    
    def browse_output(self):
        filename = filedialog.asksaveasfilename(
            title="Save Output Video As",
            defaultextension=".mp4",
            filetypes=[
                ("MP4 files", "*.mp4"),
                ("AVI files", "*.avi"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.output_file.set(filename)
    
    def update_progress(self, progress, frame_num, total_frames):
        self.progress_bar['value'] = progress
        self.progress_text.config(text=f"{progress:.1f}% - Frame {frame_num}/{total_frames}")
        self.root.update_idletasks()
    
    def process_video(self):
        if self.processing:
            messagebox.showwarning("Processing", "Already processing a video!")
            return
        
        if not self.input_file.get():
            messagebox.showerror("Error", "Please select an input video file.")
            return
        
        if not self.output_file.get():
            messagebox.showerror("Error", "Please specify an output file path.")
            return
        
        if not os.path.exists(self.input_file.get()):
            messagebox.showerror("Error", "Input file does not exist.")
            return
        
        # Disable button and show progress
        self.processing = True
        self.process_btn.config(state=tk.DISABLED, text="Processing...")
        self.progress_frame.pack(fill=tk.X, pady=20)
        self.progress_bar['value'] = 0
        
        # Run processing in separate thread
        thread = threading.Thread(target=self.run_processing)
        thread.daemon = True
        thread.start()
    
    def run_processing(self):
        try:
            corrector = EyeGazeCorrector()
            
            corrector.process_video(
                self.input_file.get(),
                self.output_file.get(),
                correction_strength=self.correction_strength.get(),
                debug=self.debug_mode.get(),
                progress_callback=self.update_progress
            )
            
            # Success
            self.root.after(0, self.processing_complete, True, "Video processed successfully!")
            
        except Exception as e:
            error_msg = f"Error processing video:\n{str(e)}"
            self.root.after(0, self.processing_complete, False, error_msg)
    
    def processing_complete(self, success, message):
        self.processing = False
        self.process_btn.config(state=tk.NORMAL, text="🎬 Process Video")
        
        if success:
            messagebox.showinfo("Success", message)
            self.progress_frame.pack_forget()
        else:
            messagebox.showerror("Error", message)


def main():
    root = tk.Tk()
    app = EyeGazeCorrectorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
