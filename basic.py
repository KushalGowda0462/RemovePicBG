from rembg import remove
from PIL import Image
import os

input_folder = "Input_Images"
output_folder = "Output_Images"

for image in os.listdir(input_folder):
    if image.endswith((".jpg", ".jpeg", ".png")):
        input_image = os.path.join(input_folder, image)
        result = remove(Image.open(input_image))
        output_path = os.path.join(output_folder, image.split('.')[0])
        result.save(output_path  + ".png")
        print(f"The processed image {image} has been saved to {output_path}.png")
        
print("All done")