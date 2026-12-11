
import cv2
import numpy as np

# Load image
img = cv2.imread("sample.jpg")

if img is None:
    print("Error: sample.jpg not found!")
    exit()

# Resize large image
height, width = img.shape[:2]
max_width = 900
max_height = 600

scale = min(max_width / width, max_height / height, 1)
if scale < 1:
    img = cv2.resize(
        img,
        (int(width * scale), int(height * scale))
    )

# Convert image to HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

selected_color = None
selected_hsv = None
color_name = "Click on a color"

# Identify approximate color name
def get_color_name(h, s, v):

    if v < 45:
        return "Black"

    if s < 40:
        if v > 200:
            return "White"
        return "Gray"

    if h < 10 or h >= 170:
        return "Red"
    elif h < 22:
        return "Orange"
    elif h < 35:
        return "Yellow"
    elif h < 85:
        return "Green"
    elif h < 100:
        return "Cyan"
    elif h < 130:
        return "Blue"
    elif h < 150:
        return "Purple"
    else:
        return "Pink"


# Mouse click function
def detect_color(event, x, y, flags, param):
    global selected_color, selected_hsv, color_name

    if event == cv2.EVENT_LBUTTONDOWN:

        selected_color = img[y, x].copy()

        pixel = np.uint8([[selected_color]])

        selected_hsv = cv2.cvtColor(
            pixel, cv2.COLOR_BGR2HSV
        )[0][0]

        h, s, v = map(int, selected_hsv)

        color_name = get_color_name(h, s, v)

        b, g, r = map(int, selected_color)

        print("Color Name:", color_name)
        print("RGB:", (r, g, b))
        print("HEX: #{:02X}{:02X}{:02X}".format(r, g, b))


def nothing(x):
    pass


# Create windows
cv2.namedWindow("Color Detection", cv2.WINDOW_NORMAL)
cv2.namedWindow("Detected Colors", cv2.WINDOW_NORMAL)

# Create slider
cv2.createTrackbar(
    "Hue Tolerance",
    "Color Detection",
    10,
    30,
    nothing
)

# Set mouse callback
cv2.setMouseCallback("Color Detection", detect_color)


# Main loop
while True:

    output = img.copy()

    if selected_color is not None:

        h, s, v = map(int, selected_hsv)

        tolerance = cv2.getTrackbarPos(
            "Hue Tolerance",
            "Color Detection"
        )

        lower = np.array([
            max(0, h - tolerance),
            max(30, s - 80),
            max(30, v - 80)
        ])

        upper = np.array([
            min(179, h + tolerance),
            255,
            255
        ])

        # Create mask
        mask = cv2.inRange(hsv, lower, upper)

        # Detect matching color pixels
        result = cv2.bitwise_and(
            img, img, mask=mask
        )

        # Get RGB and HEX
        b, g, r = map(int, selected_color)

        hex_color = "#{:02X}{:02X}{:02X}".format(
            r, g, b
        )

        # Display color information
        cv2.putText(
            output,
            "Color: " + color_name,
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (255, 255, 255), 2
        )

        cv2.putText(
            output,
            f"RGB: ({r}, {g}, {b})",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65, (255, 255, 255), 2
        )

        cv2.putText(
            output,
            "HEX: " + hex_color,
            (20, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65, (255, 255, 255), 2
        )

        # Draw selected color preview
        cv2.rectangle(
            output,
            (20, 125),
            (100, 175),
            (b, g, r),
            -1
        )

        cv2.imshow("Detected Colors", result)
        cv2.imshow("Mask", mask)

    else:
        cv2.putText(
            output,
            "Click on any color in the image",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7, (255, 255, 255), 2
        )

    cv2.imshow("Color Detection", output)

    # Press Q to exit
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
