import cv2

def preprocess_image(image_path):

    # Read image
    img = cv2.imread(image_path)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Resize image
    gray = cv2.resize(gray, None, fx=2, fy=2)

    # Light denoising
    denoise = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)

    # Save processed image
    output_path = "output/processed.png"

    cv2.imwrite(output_path, denoise)

    return output_path