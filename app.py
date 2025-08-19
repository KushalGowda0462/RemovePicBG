from flask import Flask, render_template, request, send_file
from rembg import remove
from PIL import Image
from io import BytesIO
from pathlib import Path
import zipfile, io, shutil

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    print("Backend initialized")
    if request.method == 'POST':
        if 'file' not in request.files:
            return 'No file uploaded', 400
        file = request.files['file']
        if file.filename == '':
            return 'No file selected', 400
        
        temp_input = Path("temp_input")
        temp_input.mkdir(parents=True, exist_ok=True)
        zip_file_path = temp_input/"upload.zip"
        file.save(zip_file_path)

        with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
            zip_ref.extractall(temp_input)
        
        output_folder = Path.home()/"Downloads/ output_folder_rembg"
        output_folder.mkdir(parents=True, exist_ok=True)

        if file:
            #input_image = Image.open(temp_input)
            output_image = remove(Image.open(temp_input), post_process_mask=True)
            img_io = BytesIO()
            output_image.save(output_folder/(img_io, 'PNG'))
            img_io.seek(0)
            return send_file(img_io, mimetype='image/png', as_attachment=True, download_name='_rmbg.png')
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5100)