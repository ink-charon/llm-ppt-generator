from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
import os
import random

class PPTService:
    def __init__(self):
        self.default_font = "微软雅黑"
        self.title_font_size = Pt(44)
        self.content_font_size = Pt(20)

    def create_presentation(self, slides_data, output_path, settings=None, image_paths=None):
        prs = Presentation()
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)

        if settings is None:
            settings = {}

        if image_paths is None:
            image_paths = []

        # 根据主题选择配色方案
        theme = self._detect_theme(slides_data)

        # 定义多种布局样式
        layout_styles = ['title', 'content_with_image', 'four_boxes', 'timeline', 'cards', 'numbered_list']

        for idx, slide_data in enumerate(slides_data):
            is_title_slide = idx == 0
            is_end_slide = idx == len(slides_data) - 1

            # 为每页选择不同的布局
            if is_title_slide:
                layout = 'title'
            elif is_end_slide:
                layout = 'end'
            else:
                # 循环使用不同布局
                layout = layout_styles[(idx - 1) % len(layout_styles)]

            # 获取对应的图片
            image_path = image_paths[idx] if idx < len(image_paths) else None

            self._add_styled_slide(prs, slide_data, settings, theme, layout, image_path)

        prs.save(output_path)
        return output_path

    def _detect_theme(self, slides_data):
        """根据内容检测主题类型"""
        all_text = " ".join([s.get("title", "") for s in slides_data])
        all_text = all_text.lower()

        if any(word in all_text for word in ["ai", "人工智能", "机器学习", "深度学习", "智能", "技术", "科技"]):
            return "tech"
        elif any(word in all_text for word in ["商业", "市场", "销售", "营销", "业务"]):
            return "business"
        elif any(word in all_text for word in ["教育", "学习", "培训", "课程", "教学"]):
            return "education"
        else:
            return "professional"

    def _get_theme_colors(self, theme):
        """获取主题配色方案"""
        themes = {
            "tech": {
                "gradient_start": (26, 35, 126),
                "gradient_end": (13, 71, 161),
                "accent": (33, 150, 243),
                "text": (255, 255, 255),
                "secondary": (100, 181, 246),
                "card_bg": (245, 248, 255)
            },
            "business": {
                "gradient_start": (13, 71, 161),
                "gradient_end": (25, 118, 210),
                "accent": (66, 165, 245),
                "text": (255, 255, 255),
                "secondary": (144, 202, 249),
                "card_bg": (240, 248, 255)
            },
            "education": {
                "gradient_start": (56, 142, 60),
                "gradient_end": (76, 175, 80),
                "accent": (129, 199, 132),
                "text": (255, 255, 255),
                "secondary": (165, 214, 167),
                "card_bg": (245, 255, 245)
            },
            "professional": {
                "gradient_start": (69, 90, 100),
                "gradient_end": (96, 125, 139),
                "accent": (120, 144, 156),
                "text": (255, 255, 255),
                "secondary": (176, 190, 197),
                "card_bg": (245, 250, 252)
            }
        }
        return themes.get(theme, themes["professional"])

    def _add_styled_slide(self, prs, slide_data, settings, theme, layout, image_path):
        """添加带样式的幻灯片"""
        slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(slide_layout)

        colors = self._get_theme_colors(theme)

        # 根据布局类型调用不同的方法
        if layout == 'title':
            self._add_title_slide(slide, slide_data, colors)
        elif layout == 'end':
            self._add_end_slide(slide, slide_data, colors)
        elif layout == 'content_with_image':
            self._add_content_with_image_slide(slide, slide_data, colors, image_path)
        elif layout == 'four_boxes':
            self._add_four_boxes_slide(slide, slide_data, colors)
        elif layout == 'timeline':
            self._add_timeline_slide(slide, slide_data, colors)
        elif layout == 'cards':
            self._add_cards_slide(slide, slide_data, colors)
        elif layout == 'numbered_list':
            self._add_numbered_list_slide(slide, slide_data, colors)
        else:
            self._add_content_slide(slide, slide_data, colors)

    def _add_gradient_background(self, slide, colors):
        """添加渐变背景"""
        background = slide.background
        fill = background.fill
        fill.gradient()
        fill.gradient_angle = 45.0
        fill.gradient_stops[0].color.rgb = RGBColor(*colors["gradient_start"])
        fill.gradient_stops[1].color.rgb = RGBColor(*colors["gradient_end"])

    def _add_decorative_wave(self, slide, colors):
        """添加波浪装饰"""
        # 底部波浪
        wave = slide.shapes.add_shape(
            1, Inches(0), Inches(6.5), Inches(10), Inches(1)
        )
        wave.fill.solid()
        wave.fill.fore_color.rgb = RGBColor(*colors["accent"])
        wave.fill.transparency = 0.2
        wave.line.fill.background()

    def _add_title_slide(self, slide, slide_data, colors):
        """标题页布局"""
        self._add_gradient_background(slide, colors)
        self._add_decorative_wave(slide, colors)

        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        # LOGO位置
        logo_text = slide.shapes.add_textbox(Inches(4.5), Inches(0.5), Inches(1), Inches(0.5))
        logo_frame = logo_text.text_frame
        logo_frame.text = "LOGO"
        logo_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        logo_frame.paragraphs[0].font.size = Pt(14)
        logo_frame.paragraphs[0].font.color.rgb = RGBColor(*colors["text"])

        # 主标题
        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        title_para = title_frame.paragraphs[0]
        title_para.alignment = PP_ALIGN.CENTER
        title_para.font.size = Pt(54)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(*colors["text"])

        # 副标题
        if points:
            subtitle_box = slide.shapes.add_textbox(Inches(2), Inches(4.5), Inches(6), Inches(2))
            subtitle_frame = subtitle_box.text_frame
            for i, point in enumerate(points[:3]):
                if i > 0:
                    subtitle_frame.add_paragraph()
                p = subtitle_frame.paragraphs[i]
                p.text = point
                p.alignment = PP_ALIGN.CENTER
                p.font.size = Pt(18)
                p.font.name = self.default_font
                p.font.color.rgb = RGBColor(*colors["text"])
                p.space_before = Pt(8)

    def _add_content_with_image_slide(self, slide, slide_data, colors, image_path):
        """图文混排布局 - 左文右图"""
        # 白色背景
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(255, 255, 255)

        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        # 顶部装饰条
        header = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        header.fill.solid()
        header.fill.fore_color.rgb = RGBColor(*colors["gradient_start"])
        header.line.fill.background()

        # LOGO
        logo_text = slide.shapes.add_textbox(Inches(9), Inches(0.15), Inches(0.8), Inches(0.5))
        logo_frame = logo_text.text_frame
        logo_frame.text = "LOGO"
        logo_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        logo_frame.paragraphs[0].font.size = Pt(12)
        logo_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

        # 标题（带菱形图标）
        diamond = slide.shapes.add_shape(12, Inches(0.3), Inches(1.2), Inches(0.3), Inches(0.3))
        diamond.fill.solid()
        diamond.fill.fore_color.rgb = RGBColor(*colors["accent"])
        diamond.line.fill.background()
        diamond.rotation = 45

        title_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.1), Inches(4), Inches(0.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(32)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(*colors["gradient_start"])

        # 左侧内容
        if points:
            content_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(4.5), Inches(4.5))
            content_frame = content_box.text_frame
            for i, point in enumerate(points[:4]):
                if i > 0:
                    content_frame.add_paragraph()
                p = content_frame.paragraphs[i]
                p.text = f"• {point}"
                p.font.size = Pt(16)
                p.font.name = self.default_font
                p.font.color.rgb = RGBColor(60, 60, 60)
                p.space_before = Pt(12)

        # 右侧图片
        if image_path and os.path.exists(image_path):
            slide.shapes.add_picture(image_path, Inches(5.5), Inches(2), width=Inches(4), height=Inches(4.5))
        else:
            # 占位图
            placeholder = slide.shapes.add_shape(1, Inches(5.5), Inches(2), Inches(4), Inches(4.5))
            placeholder.fill.solid()
            placeholder.fill.fore_color.rgb = RGBColor(*colors["card_bg"])
            placeholder.line.color.rgb = RGBColor(*colors["accent"])
            placeholder.line.width = Pt(2)

    def _add_four_boxes_slide(self, slide, slide_data, colors):
        """四宫格布局"""
        # 白色背景
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(255, 255, 255)

        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        # 顶部装饰
        header = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        header.fill.solid()
        header.fill.fore_color.rgb = RGBColor(*colors["gradient_start"])
        header.line.fill.background()

        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(8), Inches(0.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(28)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(255, 255, 255)

        # LOGO
        logo_text = slide.shapes.add_textbox(Inches(9), Inches(0.15), Inches(0.8), Inches(0.5))
        logo_frame = logo_text.text_frame
        logo_frame.text = "LOGO"
        logo_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        logo_frame.paragraphs[0].font.size = Pt(12)
        logo_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

        # 四个卡片
        positions = [
            (Inches(0.5), Inches(1.5)),
            (Inches(5.2), Inches(1.5)),
            (Inches(0.5), Inches(4.5)),
            (Inches(5.2), Inches(4.5))
        ]

        for i, (x, y) in enumerate(positions):
            if i >= len(points):
                break

            # 卡片背景
            card = slide.shapes.add_shape(1, x, y, Inches(4.3), Inches(2.5))
            card.fill.solid()
            card.fill.fore_color.rgb = RGBColor(*colors["accent"])
            card.line.fill.background()

            # 卡片顶部圆角装饰
            top_bar = slide.shapes.add_shape(1, x, y, Inches(4.3), Inches(0.6))
            top_bar.fill.solid()
            top_bar.fill.fore_color.rgb = RGBColor(*colors["gradient_start"])
            top_bar.line.fill.background()

            # 编号
            num_box = slide.shapes.add_textbox(x + Inches(0.2), y + Inches(0.1), Inches(0.8), Inches(0.4))
            num_frame = num_box.text_frame
            num_frame.text = f"0{i+1}"
            num_para = num_frame.paragraphs[0]
            num_para.font.size = Pt(20)
            num_para.font.bold = True
            num_para.font.color.rgb = RGBColor(255, 255, 255)

            # 内容
            content_box = slide.shapes.add_textbox(x + Inches(0.3), y + Inches(0.8), Inches(3.7), Inches(1.5))
            content_frame = content_box.text_frame
            content_frame.text = points[i]
            content_frame.word_wrap = True
            content_para = content_frame.paragraphs[0]
            content_para.font.size = Pt(14)
            content_para.font.name = self.default_font
            content_para.font.color.rgb = RGBColor(255, 255, 255)

    def _add_cards_slide(self, slide, slide_data, colors):
        """卡片布局 - 圆形编号"""
        # 白色背景
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(255, 255, 255)

        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        # 标题
        diamond = slide.shapes.add_shape(12, Inches(0.3), Inches(0.5), Inches(0.3), Inches(0.3))
        diamond.fill.solid()
        diamond.fill.fore_color.rgb = RGBColor(*colors["accent"])
        diamond.line.fill.background()
        diamond.rotation = 45

        title_box = slide.shapes.add_textbox(Inches(0.7), Inches(0.4), Inches(8), Inches(0.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(32)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(*colors["gradient_start"])

        # LOGO
        logo_text = slide.shapes.add_textbox(Inches(9), Inches(0.4), Inches(0.8), Inches(0.5))
        logo_frame = logo_text.text_frame
        logo_frame.text = "LOGO"
        logo_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        logo_frame.paragraphs[0].font.size = Pt(12)
        logo_frame.paragraphs[0].font.color.rgb = RGBColor(100, 100, 100)

        # 卡片
        positions = [
            (Inches(0.5), Inches(1.5)),
            (Inches(2.8), Inches(1.5)),
            (Inches(5.1), Inches(1.5)),
            (Inches(7.4), Inches(1.5))
        ]

        for i, (x, y) in enumerate(positions):
            if i >= len(points):
                break

            # 白色卡片
            card = slide.shapes.add_shape(1, x, y, Inches(2), Inches(5))
            card.fill.solid()
            card.fill.fore_color.rgb = RGBColor(255, 255, 255)
            card.line.color.rgb = RGBColor(200, 200, 200)
            card.line.width = Pt(1)

            # 圆形编号
            circle = slide.shapes.add_shape(9, x + Inches(0.65), y + Inches(0.3), Inches(0.7), Inches(0.7))
            circle.fill.solid()
            circle.fill.fore_color.rgb = RGBColor(*colors["accent"])
            circle.line.fill.background()

            num_box = slide.shapes.add_textbox(x + Inches(0.65), y + Inches(0.3), Inches(0.7), Inches(0.7))
            num_frame = num_box.text_frame
            num_frame.text = f"0{i+1}"
            num_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            num_para = num_frame.paragraphs[0]
            num_para.alignment = PP_ALIGN.CENTER
            num_para.font.size = Pt(20)
            num_para.font.bold = True
            num_para.font.color.rgb = RGBColor(255, 255, 255)

            # 内容
            content_box = slide.shapes.add_textbox(x + Inches(0.15), y + Inches(1.3), Inches(1.7), Inches(3.5))
            content_frame = content_box.text_frame
            content_frame.text = points[i]
            content_frame.word_wrap = True
            content_para = content_frame.paragraphs[0]
            content_para.font.size = Pt(12)
            content_para.font.name = self.default_font
            content_para.font.color.rgb = RGBColor(60, 60, 60)

        # 底部装饰
        wave = slide.shapes.add_shape(1, Inches(0), Inches(6.8), Inches(10), Inches(0.7))
        wave.fill.solid()
        wave.fill.fore_color.rgb = RGBColor(*colors["gradient_start"])
        wave.line.fill.background()

    def _add_numbered_list_slide(self, slide, slide_data, colors):
        """编号列表布局"""
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(255, 255, 255)

        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        header = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
        header.fill.solid()
        header.fill.fore_color.rgb = RGBColor(*colors["gradient_start"])
        header.line.fill.background()

        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(8), Inches(0.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(28)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(255, 255, 255)

        y_start = 1.5
        for i, point in enumerate(points[:3]):
            y = Inches(y_start + i * 1.7)
            num_box_shape = slide.shapes.add_shape(1, Inches(0.8), y, Inches(0.8), Inches(0.8))
            num_box_shape.fill.solid()
            num_box_shape.fill.fore_color.rgb = RGBColor(*colors["accent"])
            num_box_shape.line.fill.background()

            num_text = slide.shapes.add_textbox(Inches(0.8), y, Inches(0.8), Inches(0.8))
            num_frame = num_text.text_frame
            num_frame.text = f"0{i+1}"
            num_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
            num_para = num_frame.paragraphs[0]
            num_para.alignment = PP_ALIGN.CENTER
            num_para.font.size = Pt(24)
            num_para.font.bold = True
            num_para.font.color.rgb = RGBColor(255, 255, 255)

            content_bg = slide.shapes.add_shape(1, Inches(2), y, Inches(7.5), Inches(1.2))
            content_bg.fill.solid()
            content_bg.fill.fore_color.rgb = RGBColor(245, 245, 245)
            content_bg.line.fill.background()

            content_box = slide.shapes.add_textbox(Inches(2.2), y + Inches(0.1), Inches(7.1), Inches(1))
            content_frame = content_box.text_frame
            content_frame.text = point
            content_frame.word_wrap = True
            content_para = content_frame.paragraphs[0]
            content_para.font.size = Pt(16)
            content_para.font.name = self.default_font
            content_para.font.color.rgb = RGBColor(60, 60, 60)

    def _add_timeline_slide(self, slide, slide_data, colors):
        """时间线布局"""
        self._add_gradient_background(slide, colors)
        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(0.8))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(36)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(*colors["text"])

        for i, point in enumerate(points[:4]):
            x = Inches(0.8 + i * 2.3)
            y = Inches(2.5)

            box = slide.shapes.add_shape(1, x, y, Inches(2), Inches(3))
            box.fill.solid()
            box.fill.fore_color.rgb = RGBColor(255, 255, 255)
            box.fill.transparency = 0.1
            box.line.color.rgb = RGBColor(*colors["accent"])
            box.line.width = Pt(2)

            num_box = slide.shapes.add_textbox(x, y + Inches(0.2), Inches(2), Inches(0.5))
            num_frame = num_box.text_frame
            num_frame.text = f"0{i+1}"
            num_para = num_frame.paragraphs[0]
            num_para.alignment = PP_ALIGN.CENTER
            num_para.font.size = Pt(24)
            num_para.font.bold = True
            num_para.font.color.rgb = RGBColor(*colors["text"])

            content_box = slide.shapes.add_textbox(x + Inches(0.15), y + Inches(0.9), Inches(1.7), Inches(2))
            content_frame = content_box.text_frame
            content_frame.text = point
            content_frame.word_wrap = True
            content_para = content_frame.paragraphs[0]
            content_para.font.size = Pt(14)
            content_para.font.name = self.default_font
            content_para.font.color.rgb = RGBColor(*colors["text"])

    def _add_content_slide(self, slide, slide_data, colors):
        """默认内容页"""
        self._add_gradient_background(slide, colors)
        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_para = title_frame.paragraphs[0]
        title_para.font.size = Pt(36)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(*colors["text"])

        if points:
            content_box = slide.shapes.add_textbox(Inches(0.8), Inches(2), Inches(8.5), Inches(5))
            content_frame = content_box.text_frame
            for i, point in enumerate(points):
                if i > 0:
                    content_frame.add_paragraph()
                p = content_frame.paragraphs[i]
                p.text = f"• {point}"
                p.font.size = Pt(20)
                p.font.name = self.default_font
                p.font.color.rgb = RGBColor(*colors["text"])
                p.space_before = Pt(15)

    def _add_end_slide(self, slide, slide_data, colors):
        """结束页"""
        self._add_gradient_background(slide, colors)
        title = slide_data.get("title", "")
        points = slide_data.get("points", [])

        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        title_para = title_frame.paragraphs[0]
        title_para.alignment = PP_ALIGN.CENTER
        title_para.font.size = Pt(48)
        title_para.font.bold = True
        title_para.font.name = self.default_font
        title_para.font.color.rgb = RGBColor(*colors["text"])

        if points:
            content_box = slide.shapes.add_textbox(Inches(2), Inches(4.5), Inches(6), Inches(2))
            content_frame = content_box.text_frame
            for i, point in enumerate(points[:3]):
                if i > 0:
                    content_frame.add_paragraph()
                p = content_frame.paragraphs[i]
                p.text = f"✓ {point}"
                p.alignment = PP_ALIGN.CENTER
                p.font.size = Pt(20)
                p.font.name = self.default_font
                p.font.color.rgb = RGBColor(*colors["text"])
                p.space_before = Pt(10)
