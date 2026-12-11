# Color Detection Using Python and OpenCV

## Project Description
Color Detection is a computer vision project developed using Python, OpenCV, and NumPy. It allows users to select a color from an image by clicking on it. The system identifies the approximate color name and displays its RGB and HEX values. It also highlights similar colors present in the image.

## Features
- Detect colors by clicking on any pixel in an image.
- Display the approximate name of the selected color.
- Display RGB (Red, Green, Blue) values.
- Display the HEX color code.
- Show a preview of the selected color.
- Highlight similar colors in the image.
- Adjust color detection using a Hue Tolerance slider.
- Resize large images to fit the screen.

## Technologies Used
- Python 3
- OpenCV
- NumPy

## Project Structure
```text
Color-Detection/
│
├── color_detection.py
├── sample.jpg
├── requirements.txt
└── README.md
```

## Installation and Setup

**Step 1: Clone the repository**
```bash
git clone https://github.com/Chandu-1-space/Color-Detection.git
```

**Step 2: Open the project folder**
```bash
cd Color-Detection
```

**Step 3: Install the required libraries**
```bash
pip install -r requirements.txt
```

## How to Run the Project

Execute the following command:
```bash
python color_detection.py
```

## How It Works
1. The program loads an input image.
2. The image is converted from BGR to HSV color space.
3. The user clicks on a color in the image.
4. The system reads the selected pixel's color values.
5. It identifies the approximate color name and displays RGB and HEX values.
6. It creates a color mask to highlight pixels with similar colors.
7. The Hue Tolerance slider adjusts the detection range.

## Applications
- Image processing.
- Color identification.
- Computer vision applications.
- Basic digital image analysis.

## Developed By
*Chandu Neelam*

B.Tech – Artificial Intelligence and Data Science