# Underwater Spark and Bubble Tracking

A comprehensive Jupyter notebook for analyzing high-speed camera data of underwater spark ignition and bubble formation. This tool converts TIFF image sequences to videos and tracks spark and bubble growth over time with physical unit calibration.

## Features

### Video Creation
- **Regular Video**: Converts TIFF image sequences to MP4 videos at configurable frame rates
- **Enhanced Video**: Creates processed videos with image enhancements to reveal details in bright/overexposed regions
- Handles high-speed camera data (500k-5M fps original frame rates)
- Automatically sorts images by frame number

### Image Calibration (Optional)
- **Pixel-to-Physical Conversion**: Interactive calibration to convert pixel measurements to physical dimensions (mm)
- Click two points on a known distance to establish scale
- All subsequent measurements (spark and bubble tracking) automatically use calibrated units
- Can be skipped if only pixel measurements are needed

### Spark Tracking
- **Edge Detection**: Detects spark edges (white/gray boundary) and measures growth over time
- **Interactive Region Selection**: Click on the image to select the center of the tracking region
- **Multiple Detection Methods**: Gradient, Canny, or threshold-based edge detection
- **Visualization**: Preview tracking on first image, plot growth over time, export to CSV
- **Tracking Video**: Creates annotated video showing spark tracking with visual overlays

### Bubble Tracking
- **Surface Detection**: Detects bubble surface boundaries (works for both bright and dark bubbles)
- **Manual Boundary Option**: Optionally trace bubble boundaries manually on reference frames for improved accuracy
- **Automatic Detection**: Uses contour detection with circularity filtering for automatic bubble tracking
- **Interpolation**: Manual references are interpolated across all frames
- **Visualization**: Preview tracking, plot growth over time, export to CSV
- **Tracking Video**: Creates annotated video showing bubble tracking with visual overlays

## Installation

### Prerequisites
- Python 3.7+
- Jupyter Notebook or JupyterLab

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Required Packages
- `opencv-python>=4.5.0` - Image processing and video creation
- `Pillow>=9.0.0` - TIFF image reading
- `numpy>=1.21.0` - Numerical operations
- `matplotlib>=3.5.0` - Visualization and interactive plotting
- `imageio>=2.9.0` - Video writing (optional, for enhanced video features)

### Interactive Features (Optional)
For interactive features (calibration, manual selection), you may need:
- `ipympl` for `%matplotlib widget` backend (recommended for JupyterLab)
- Or a GUI backend like `tkinter` (usually included with Python) for `%matplotlib tk`

## Usage

### Main Notebook
Open `underwater_spark_and_bubble.ipynb` in Jupyter Notebook or JupyterLab.

### Workflow

1. **Part 1: Create Regular Video**
   - Set configuration (folder path, frame rate, output filename)
   - Run cells to create basic video from TIFF images

2. **Part 1.5: Image Calibration (Optional)**
   - Set `perform_calibration = True` and `physical_distance_mm`
   - Click two points on a known distance in the first image
   - All subsequent measurements will be in millimeters

3. **Part 2: Create Enhanced Video (Optional)**
   - Configure enhancement parameters
   - Create processed video with improved visibility in bright regions

4. **Part 3: Spark Tracking (Optional)**
   - Configure tracking region (use interactive click-to-select or manual coordinates)
   - Set edge detection parameters
   - Preview tracking on first image
   - Track spark growth across all frames
   - Visualize results and export to CSV
   - Create tracking visualization video

5. **Part 4: Bubble Tracking (Optional)**
   - Configure tracking region and detection parameters
   - Optionally collect manual bubble references (click 3 points on bubble edge for selected frames)
   - Preview tracking on first image
   - Track bubble growth across all frames
   - Visualize results and export to CSV
   - Create tracking visualization video

### Input File Format

The notebook expects TIFF images with naming pattern:
```
Camera_XX_XX_XX_XXX.tiff
```
Where `XXX` is a 3-digit frame number (e.g., `Camera_12_24_49_001.tiff`, `Camera_12_24_49_002.tiff`, ...)

### Configuration Examples

#### Basic Video Creation
```python
folder_path = "/path/to/folder/with/tiff/files"
fps = 25  # Output frame rate
original_fps = 500000  # Original camera frame rate (for reference)
output_filename = None  # Auto-generated if None
```

#### Spark Tracking with Interactive Center Selection
```python
use_click_to_select_center = True  # Click on image to select center
tracking_region_size = 200  # Size of square region in pixels
white_threshold = 200  # Threshold for spark region
gray_threshold = 150   # Threshold for background
edge_method = 'gradient'  # 'gradient', 'canny', or 'threshold'
```

#### Bubble Tracking with Manual References
```python
bubble_use_manual_boundary = True  # Enable manual boundary selection
bubble_reference_frames = [5, 50, 150]  # Frames to manually trace
bubble_threshold = 180  # Edge detection threshold
bubble_edge_method = 'contour'  # 'contour', 'gradient', or 'canny'
```

## Output Files

### Videos
- `Camera_XX_XX_XX_25fps.mp4` - Regular video
- `Camera_XX_XX_XX_enhanced_25fps.mp4` - Enhanced video
- `Camera_XX_XX_XX_spark_tracking.mp4` - Spark tracking visualization
- `Camera_XX_XX_XX_bubble_tracking.mp4` - Bubble tracking visualization

### Data Exports
- `spark_growth_data.csv` - Spark area and radius over time (pixels and mm if calibrated)
- `bubble_growth_data.csv` - Bubble area and radius over time (pixels and mm if calibrated)

## Key Features Explained

### Interactive Center Selection
Instead of manually entering pixel coordinates, you can click directly on the image to select the tracking region center. This is especially useful when the spark/bubble location varies between experiments.

### Manual Bubble Boundary Selection
For challenging bubble tracking scenarios (e.g., bubbles transitioning from bright to dark), you can manually trace the bubble boundary on a few reference frames. The system interpolates these boundaries across all frames for consistent tracking.

### Physical Unit Calibration
After calibration, all measurements (area, radius) are automatically converted to millimeters. Plots, CSV exports, and video overlays display physical units when calibration data is available.

## Troubleshooting

### Interactive Features Not Working
- **Issue**: `plt.ginput()` shows white image or doesn't respond
- **Solution**: Try switching matplotlib backend:
  - For JupyterLab: `%matplotlib widget` (requires `ipympl`)
  - For Jupyter Notebook: `%matplotlib tk` or `%matplotlib qt`

### Video Frame Size Issues
- **Issue**: Video frames are inconsistent size or misaligned
- **Solution**: The notebook automatically pads frames to ensure consistent dimensions. If issues persist, check that all input images have the same dimensions.

### Tracking Not Detecting Features
- **Spark Tracking**: Adjust `white_threshold` and `gray_threshold` based on your image brightness
- **Bubble Tracking**: Try manual boundary selection if automatic detection fails, or adjust `bubble_threshold` and `bubble_min_circularity`

## Notes

- The notebook expects TIFF files with frame numbers in the format `_XXX.tiff` where XXX is a 3-digit number
- Each folder typically contains 256 images (though the script works with any number)
- The original frame rate (500k-5M fps) is only used for informational purposes; the output is always at the specified fps (default 25 fps)
- Calibration is optional but recommended for physical measurements
- All tracking features work independently - you can use spark tracking, bubble tracking, or both

## License

This project is provided as-is for research purposes.

## Repository

GitHub: https://github.com/Piyushjhu/Underwater_spark_bubble_tracking
