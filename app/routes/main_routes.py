from flask import Blueprint, render_template, request, jsonify
import os
import uuid
from app.services.llm_service import LLMService
from app.services.pdf_service import PDFService
from app.services.ppt_service import PPTService
from app.services.image_service import ImageService
from app.utils.file_handler import save_uploaded_file, generate_download_response
from app.utils.validators import validate_query
from config import UPLOAD_FOLDER, OUTPUT_FOLDER

main_bp = Blueprint('main', __name__)

llm_service = LLMService()
pdf_service = PDFService()
ppt_service = PPTService()
image_service = ImageService()

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/generate', methods=['POST'])
def generate_ppt():
    try:
        query = request.form.get('query', '').strip()
        pdf_file = request.files.get('pdf_file')

        settings = {
            "bg_color": tuple(map(int, request.form.get('bg_color', '255,255,255').split(','))),
            "title_color": tuple(map(int, request.form.get('title_color', '0,0,0').split(','))),
            "content_color": tuple(map(int, request.form.get('content_color', '0,0,0').split(',')))
        }

        slides_data = []

        if pdf_file and pdf_file.filename:
            pdf_path = save_uploaded_file(pdf_file, UPLOAD_FOLDER)
            pdf_content = pdf_service.parse_pdf(pdf_path, extract_images_flag=False)

            summary = llm_service.summarize_pdf_content(pdf_content['full_text'])

            outline = llm_service.generate_ppt_outline(f"PDF内容摘要: {summary}", num_slides=8)
            slides_data = outline.get('slides', [])

        elif query:
            valid, error_msg = validate_query(query)
            if not valid:
                return jsonify({"error": error_msg}), 400

            outline = llm_service.generate_ppt_outline(query, num_slides=10)
            slides_data = outline.get('slides', [])

        else:
            return jsonify({"error": "请提供查询内容或上传PDF文件"}), 400

        if not slides_data:
            return jsonify({"error": "无法生成PPT内容"}), 500

        # 确保输出目录存在
        os.makedirs(OUTPUT_FOLDER, exist_ok=True)

        # 检测主题
        theme = ppt_service._detect_theme(slides_data)

        # 为每页生成相关图片
        image_paths = []
        for slide in slides_data:
            title = slide.get("title", "")
            # 为每页搜索相关图片
            image_path = image_service.search_and_download_image(title, theme)
            image_paths.append(image_path)

        output_filename = f"presentation_{uuid.uuid4().hex[:8]}.pptx"
        output_path = os.path.abspath(os.path.join(OUTPUT_FOLDER, output_filename))

        # 生成PPT（传入图片路径）
        ppt_service.create_presentation(slides_data, output_path, settings, image_paths)

        # 验证文件是否生成
        if not os.path.exists(output_path):
            return jsonify({"error": "PPT文件生成失败"}), 500

        return jsonify({
            "success": True,
            "message": "PPT生成成功",
            "download_url": f"/download/{output_filename}",
            "filename": output_filename
        })

    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        print(f"生成PPT错误: {error_detail}")
        return jsonify({"error": f"生成失败: {str(e)}"}), 500

@main_bp.route('/download/<filename>')
def download_ppt(filename):
    try:
        # 使用绝对路径
        filepath = os.path.abspath(os.path.join(OUTPUT_FOLDER, filename))

        if not os.path.exists(filepath):
            return jsonify({"error": f"文件不存在: {filepath}"}), 404

        return generate_download_response(filepath, filename)
    except Exception as e:
        return jsonify({"error": f"下载失败: {str(e)}"}), 500
