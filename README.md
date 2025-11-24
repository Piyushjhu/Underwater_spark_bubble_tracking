# TIFF to Video Converter

This script converts multiple TIFF image files to a 25 fps video file.

## Features

- Reads TIFF images with naming pattern: `Camera_XX_XX_XX_XXX.tiff` where `XXX` is the 3-digit frame number
- Automatically sorts images by frame number
- Creates MP4 video at 25 fps (configurable)
- Handles high-speed camera data (500k-5M fps original frame rates)

## Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic usage:
```bash
python create_video_from_tiff.py /path/to/folder/with/tiff/files
```

### With custom output frame rate:
```bash
python create_video_from_tiff.py /path/to/folder --fps 30
```

### With original frame rate for reference:
```bash
python create_video_from_tiff.py /path/to/folder --original-fps 1000000
```

### With custom output filename:
```bash
python create_video_from_tiff.py /path/to/folder --output my_video.mp4
```

### All options:
```bash
python create_video_from_tiff.py /path/to/folder --fps 25 --original-fps 500000 --output output_video.mp4
```

## Arguments

- `folder`: Path to folder containing TIFF files (required)
- `--fps`: Output video frame rate (default: 25 fps)
- `--original-fps`: Original frame rate for reference/info (optional)
- `--output`: Output video filename (default: auto-generated)

## Output

The video file will be created in the same folder as the input TIFF files, with a name like `Camera_11_03_32_25fps.mp4` (based on the input file pattern).

## Notes

- The script expects TIFF files with frame numbers in the format `_XXX.tiff` where XXX is a 3-digit number
- Each folder should contain 256 images (though the script will work with any number)
- The original frame rate (500k-5M fps) is only used for informational purposes; the output is always at the specified fps (default 25 fps)

