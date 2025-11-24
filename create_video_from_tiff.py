#!/usr/bin/env python3
"""
Script to convert multiple TIFF images to a 25 fps video file.

This script reads TIFF images with naming pattern like 'Camera_11_03_32_001.tiff'
where the last 3 digits after the underscore represent the frame number.
Each folder should contain 256 images.
The original frame rate (500k-5M fps) is used for timing calculations,
but output video is always 25 fps.
"""

import os
import re
import argparse
from pathlib import Path
from PIL import Image
import cv2
import numpy as np


def extract_frame_number(filename):
    """
    Extract frame number from filename pattern: Camera_XX_XX_XX_XXX.tiff
    
    Args:
        filename: Name of the file (e.g., 'Camera_11_03_32_001.tiff')
    
    Returns:
        Frame number as integer, or None if pattern doesn't match
    """
    # Pattern to match: anything ending with _XXX.tiff where XXX is 3 digits
    match = re.search(r'_(\d{3})\.tiff$', filename, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return None


def get_tiff_files(folder_path):
    """
    Get all TIFF files from folder and sort by frame number.
    
    Args:
        folder_path: Path to folder containing TIFF files
    
    Returns:
        List of sorted file paths
    """
    folder = Path(folder_path)
    tiff_files = []
    
    # Find all TIFF files
    for file_path in folder.glob('*.tiff'):
        frame_num = extract_frame_number(file_path.name)
        if frame_num is not None:
            tiff_files.append((frame_num, file_path))
    
    # Sort by frame number
    tiff_files.sort(key=lambda x: x[0])
    
    return [str(file_path) for _, file_path in tiff_files]


def read_tiff_image(file_path):
    """
    Read TIFF image and convert to BGR format for OpenCV.
    
    Args:
        file_path: Path to TIFF file
    
    Returns:
        numpy array in BGR format (for OpenCV)
    """
    # Use PIL to read TIFF (handles various TIFF formats better)
    img = Image.open(file_path)
    
    # Convert to RGB if needed
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Convert PIL image to numpy array
    img_array = np.array(img)
    
    # Convert RGB to BGR for OpenCV
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    
    return img_bgr


def create_video_from_tiff(folder_path, output_filename=None, fps=25, original_fps=None):
    """
    Create a video file from TIFF images in a folder.
    
    Args:
        folder_path: Path to folder containing TIFF files
        output_filename: Name of output video file (default: auto-generated)
        fps: Output video frame rate (default: 25 fps)
        original_fps: Original frame rate for reference (optional)
    """
    folder_path = Path(folder_path)
    
    if not folder_path.exists():
        raise ValueError(f"Folder does not exist: {folder_path}")
    
    # Get sorted list of TIFF files
    print(f"Scanning folder: {folder_path}")
    tiff_files = get_tiff_files(folder_path)
    
    if not tiff_files:
        raise ValueError(f"No TIFF files found matching the pattern in: {folder_path}")
    
    print(f"Found {len(tiff_files)} TIFF files")
    
    # Generate output filename if not provided
    if output_filename is None:
        # Extract base name from first file (e.g., 'Camera_11_03_32' from 'Camera_11_03_32_001.tiff')
        first_file = Path(tiff_files[0]).stem
        base_name = re.sub(r'_\d{3}$', '', first_file)
        output_filename = f"{base_name}_25fps.mp4"
    
    output_path = folder_path / output_filename
    
    # Read first image to get dimensions
    print("Reading first image to determine video dimensions...")
    first_img = read_tiff_image(tiff_files[0])
    height, width = first_img.shape[:2]
    
    print(f"Video dimensions: {width}x{height}")
    print(f"Output frame rate: {fps} fps")
    if original_fps:
        print(f"Original frame rate: {original_fps:,} fps")
    
    # Initialize video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video_writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
    
    if not video_writer.isOpened():
        raise RuntimeError("Failed to open video writer. Check codec support.")
    
    # Process each image
    print(f"\nProcessing {len(tiff_files)} images...")
    for i, tiff_file in enumerate(tiff_files, 1):
        try:
            img = read_tiff_image(tiff_file)
            
            # Ensure image dimensions match
            if img.shape[:2] != (height, width):
                img = cv2.resize(img, (width, height))
            
            video_writer.write(img)
            
            if i % 50 == 0 or i == len(tiff_files):
                print(f"Processed {i}/{len(tiff_files)} images", end='\r')
        
        except Exception as e:
            print(f"\nError processing {tiff_file}: {e}")
            continue
    
    # Release video writer
    video_writer.release()
    
    print(f"\n\nVideo created successfully: {output_path}")
    print(f"Total frames: {len(tiff_files)}")
    print(f"Video duration: {len(tiff_files) / fps:.2f} seconds")


def main():
    parser = argparse.ArgumentParser(
        description='Convert TIFF images to 25 fps video file',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python create_video_from_tiff.py /path/to/folder
  python create_video_from_tiff.py /path/to/folder --fps 30
  python create_video_from_tiff.py /path/to/folder --original-fps 1000000
  python create_video_from_tiff.py /path/to/folder --output my_video.mp4
        """
    )
    
    parser.add_argument(
        'folder',
        type=str,
        help='Path to folder containing TIFF files'
    )
    
    parser.add_argument(
        '--fps',
        type=float,
        default=25.0,
        help='Output video frame rate (default: 25 fps)'
    )
    
    parser.add_argument(
        '--original-fps',
        type=float,
        default=None,
        help='Original frame rate for reference (e.g., 500000 for 500k fps)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='Output video filename (default: auto-generated from input pattern)'
    )
    
    args = parser.parse_args()
    
    try:
        create_video_from_tiff(
            folder_path=args.folder,
            output_filename=args.output,
            fps=args.fps,
            original_fps=args.original_fps
        )
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    exit(main())

