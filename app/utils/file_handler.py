from werkzeug.utils import secure_filename
from flask import send_file
import os
from config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file, upload_folder):
    if not file or file.filename == '':
        raise ValueError("没有选择文件")

    if not allowed_file(file.filename):
        raise ValueError("不支持的文件类型")

    filename = secure_filename(file.filename)
    filepath = os.path.join(upload_folder, filename)

    os.makedirs(upload_folder, exist_ok=True)
    file.save(filepath)

    return filepath

def generate_download_response(filepath, filename):
    if not os.path.exists(filepath):
        raise FileNotFoundError("文件不存在")

    return send_file(
        filepath,
        as_attachment=True,
        download_name=filename
    )
