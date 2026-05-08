import pytesseract
from PIL import Image


def extract_text(image_path):

    img = Image.open(image_path)

    custom_config = r'--oem 3 --psm 6'

    text = pytesseract.image_to_string(
        img,
        config=custom_config,
        lang='eng'
    )

    return text