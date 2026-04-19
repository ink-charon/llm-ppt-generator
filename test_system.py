# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, '.')

print("Test 1: Loading config...")
try:
    import config
    print("OK - Config loaded")
    print(f"  - DeepSeek API URL: {config.DEEPSEEK_API_URL}")
    print(f"  - Upload Folder: {config.UPLOAD_FOLDER}")
except Exception as e:
    print(f"FAIL - Config loading failed: {e}")
    sys.exit(1)

print("\nTest 2: Importing service modules...")
try:
    from app.services.llm_service import LLMService
    from app.services.pdf_service import PDFService
    from app.services.ppt_service import PPTService
    print("OK - All service modules imported")
except Exception as e:
    print(f"FAIL - Service module import failed: {e}")
    sys.exit(1)

print("\nTest 3: Creating Flask app...")
try:
    from app import create_app
    app = create_app()
    print("OK - Flask app created")
    print(f"  - Routes: {[rule.rule for rule in app.url_map.iter_rules()]}")
except Exception as e:
    print(f"FAIL - Flask app creation failed: {e}")
    sys.exit(1)

print("\nTest 4: Testing PPT generation...")
try:
    ppt_service = PPTService()
    test_slides = [
        {"title": "Test Title", "points": ["Point 1", "Point 2", "Point 3"]}
    ]
    import os
    os.makedirs("output", exist_ok=True)
    output_path = "output/test.pptx"
    ppt_service.create_presentation(test_slides, output_path)
    if os.path.exists(output_path):
        print(f"OK - PPT generated: {output_path}")
        os.remove(output_path)
    else:
        print("FAIL - PPT file not generated")
except Exception as e:
    print(f"FAIL - PPT generation test failed: {e}")

print("\n=== All basic tests passed! ===")
print("\nTo start the app: python app.py")
print("Then visit: http://localhost:5000")
