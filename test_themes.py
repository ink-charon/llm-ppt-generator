# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, '.')

from app.services.ppt_service import PPTService

print("=== Testing Different Theme Styles ===\n")

ppt_service = PPTService()

# 测试不同主题
themes_data = {
    "tech": {
        "slides": [
            {
                "title": "人工智能技术发展",
                "points": ["演讲人：技术专家", "日期：2026年4月", "探索AI前沿技术"]
            },
            {
                "title": "深度学习革命",
                "points": ["神经网络架构创新", "大规模预训练模型", "多模态AI应用", "AGI研究进展"]
            },
            {
                "title": "总结与展望",
                "points": ["技术持续突破", "应用场景扩展", "未来充满机遇"]
            }
        ]
    },
    "business": {
        "slides": [
            {
                "title": "2026年市场战略规划",
                "points": ["汇报人：市场部", "日期：2026年4月", "全年业务发展蓝图"]
            },
            {
                "title": "核心业务增长点",
                "points": ["数字化转型加速", "客户体验优化", "新市场拓展", "品牌价值提升"]
            },
            {
                "title": "战略目标",
                "points": ["营收增长30%", "市场份额扩大", "客户满意度提升"]
            }
        ]
    },
    "education": {
        "slides": [
            {
                "title": "在线教育创新实践",
                "points": ["主讲：教育专家", "日期：2026年4月", "探索教育数字化转型"]
            },
            {
                "title": "教学模式创新",
                "points": ["混合式学习", "个性化教学", "AI辅助教学", "学习效果评估"]
            },
            {
                "title": "未来展望",
                "points": ["技术赋能教育", "提升学习体验", "促进教育公平"]
            }
        ]
    }
}

os.makedirs("output", exist_ok=True)

for theme_name, data in themes_data.items():
    print(f"Generating {theme_name} theme PPT...")
    output_path = f"output/test_{theme_name}_theme.pptx"

    settings = {}
    ppt_service.create_presentation(data["slides"], output_path, settings)

    if os.path.exists(output_path):
        file_size = os.path.getsize(output_path)
        print(f"  OK - {output_path} ({file_size} bytes)\n")
    else:
        print(f"  FAIL - {output_path}\n")

print("=== All theme PPTs generated! ===")
print("\nGenerated files:")
print("  - output/test_tech_theme.pptx (AI/Tech theme)")
print("  - output/test_business_theme.pptx (Business theme)")
print("  - output/test_education_theme.pptx (Education theme)")
