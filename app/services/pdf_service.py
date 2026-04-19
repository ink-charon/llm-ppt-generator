import pdfplumber
import fitz
import os
from PIL import Image
import io

class PDFService:
    def __init__(self):
        pass

    def extract_text(self, pdf_path):
        text_content = []

        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        text_content.append({
                            "page": page_num,
                            "text": text.strip()
                        })
        except Exception as e:
            raise Exception(f"PDF文本提取失败: {str(e)}")

        return text_content

    def extract_images(self, pdf_path, output_dir):
        images = []

        try:
            doc = fitz.open(pdf_path)

            for page_num in range(len(doc)):
                page = doc[page_num]
                image_list = page.get_images()

                for img_index, img in enumerate(image_list):
                    xref = img[0]
                    base_image = doc.extract_image(xref)
                    image_bytes = base_image["image"]
                    image_ext = base_image["ext"]

                    image_filename = f"page{page_num + 1}_img{img_index + 1}.{image_ext}"
                    image_path = os.path.join(output_dir, image_filename)

                    with open(image_path, "wb") as img_file:
                        img_file.write(image_bytes)

                    images.append({
                        "page": page_num + 1,
                        "path": image_path,
                        "filename": image_filename
                    })

            doc.close()
        except Exception as e:
            raise Exception(f"PDF图片提取失败: {str(e)}")

        return images

    def parse_pdf(self, pdf_path, extract_images_flag=True):
        result = {
            "text_content": [],
            "images": [],
            "full_text": ""
        }

        result["text_content"] = self.extract_text(pdf_path)
        result["full_text"] = "\n\n".join([page["text"] for page in result["text_content"]])

        if extract_images_flag:
            output_dir = os.path.join("uploads", "images")
            os.makedirs(output_dir, exist_ok=True)
            result["images"] = self.extract_images(pdf_path, output_dir)

        return result
