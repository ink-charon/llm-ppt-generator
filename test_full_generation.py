# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, '.')

print("=== End-to-End PPT Generation Test ===\n")

# 测试1: 导入模块
print("1. Importing modules...")
try:
    from app.services.llm_service import LLMService
    from app.services.ppt_service import PPTService
    print("   OK - Modules imported\n")
except Exception as e:
    print(f"   FAIL - {e}\n")
    sys.exit(1)

# 测试2: 创建服务实例
print("2. Creating service instances...")
try:
    llm_service = LLMService()
    ppt_service = PPTService()
    print("   OK - Services created\n")
except Exception as e:
    print(f"   FAIL - {e}\n")
    sys.exit(1)

# 测试3: 模拟生成PPT数据
print("3. Creating test slides data...")
test_slides = [
    {
        "title": "人工智能的发展历史",
        "points": [
            "主讲人：测试用户",
            "日期：2026年4月",
            "探索AI从概念萌芽到当今突破的演进历程"
        ]
    },
    {
        "title": "一、人工智能的起源（1950s-1960s）",
        "points": [
            "1950年：图灵发表《计算机器与智能》",
            "1956年：达特茅斯会议正式提出AI术语",
            "早期AI研究聚焦于符号推理和问题求解"
        ]
    },
    {
        "title": "二、AI的发展阶段",
        "points": [
            "第一次AI热潮（1956-1974）",
            "AI寒冬期（1974-1980）",
            "专家系统时代（1980-1987）",
            "深度学习革命（2010至今）"
        ]
    },
    {
        "title": "总结",
        "points": [
            "AI经历了多次起伏",
            "当前正处于快速发展期",
            "未来充满无限可能"
        ]
    }
]
print(f"   OK - Created {len(test_slides)} slides\n")

# 测试4: 生成PPT
print("4. Generating PPT file...")
try:
    os.makedirs("output", exist_ok=True)
    output_path = "output/test_full.pptx"

    settings = {
        "bg_color": (255, 255, 255),
        "title_color": (0, 0, 128),
        "content_color": (0, 0, 0)
    }

    ppt_service.create_presentation(test_slides, output_path, settings)

    if os.path.exists(output_path):
        file_size = os.path.getsize(output_path)
        print(f"   OK - PPT generated: {output_path}")
        print(f"   File size: {file_size} bytes\n")
    else:
        print("   FAIL - PPT file not created\n")
        sys.exit(1)

except Exception as e:
    print(f"   FAIL - {e}\n")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("=== All tests passed! ===")
print(f"\nGenerated PPT: {os.path.abspath(output_path)}")
print("You can open this file in PowerPoint to verify the content.")
