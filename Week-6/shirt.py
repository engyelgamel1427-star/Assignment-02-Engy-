import os
import sys
from PIL import Image, ImageOps

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

valid_extensions = (".jpg", ".jpeg", ".png")
input_ext = os.path.splitext(sys.argv[1])[1].lower()
output_ext = os.path.splitext(sys.argv[2])[1].lower()

if input_ext not in valid_extensions:
    sys.exit("Invalid input")
if output_ext not in valid_extensions:
    sys.exit("Invalid output")
if input_ext != output_ext:
    sys.exit("Input and output have different extensions")

try:
    shirt = Image.open("shirt.png")
    with Image.open(sys.argv[1]) as photo:
        photo = ImageOps.fit(photo, shirt.size)
        photo.paste(shirt, shirt)
        photo.save(sys.argv[2])
except FileNotFoundError:
    sys.exit("Input does not exist")
