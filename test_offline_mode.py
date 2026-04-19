# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, '.')

from app.services.llm_service import LLMService
from app.services.ppt_service import PPTService
from app.services.image_service import ImageService

print("=== Testing Offline Mode (Fallback) ===\n")

# 测试离线模式
llm_service = LLMService()
ppt_service = PPTService()
image_service = ImageService()

print("1. Generating PPT outline (offline mode)...")
topic = "人工智能的发展历史"

# 直接使用fallback方法
outline = llm_service._generate_fallback_outline(topic, 8)

print(f"   Generated {len(outline['slides'])} slides")
for i, slide in enumerate(outline['slides'][:3], 1):
    print(f"   Slide {i}: {slide['title']}")

print("\n2. Generating images...")
theme = ppt_service._detect_theme(outline['slides'])
print(f"   Detected theme: {theme}")

image_paths = []
for slide in outline['slides']:
    title = slide.get("title", "")
    image_path = image_service.search_and_download_image(title, theme)
    image_paths.append(image_path)
    print(f"   Image for '{title[:30]}...': {os.path.basename(image_path)}")

print("\n3. Creating PPT with multiple layouts...")
os.makedirs("output", exist_ok=True)
output_path = "output/test_offline_mode.pptx"

settings = {}
ppt_service.create_presentation(outline['slides'], output_path, settings, image_paths)

if os.path.exists(output_path):
    file_size = os.path.getsize(output_path)
    print(f"\n✓ PPT generated successfully!")
    print(f"  File: {output_path}")
    print(f"  Size: {file_size} bytes")
    print(f"  Slides: {len(outline['slides'])}")
    print(f"  Theme: {theme}")
else:
    print("\n✗ PPT generation failed")

print("\n=== Test Complete ===")
print("\nNote: This test uses offline mode (no API calls)")
print("Open the generated PPT to see the multiple layout styles!")
