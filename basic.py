from rembg import remove
from PIL import Image


input = Image.open('download.jpg')

output = remove(input)

output.save('kappe.png')