from report_generator import ReportGenerator

try:
    gen = ReportGenerator()
    # Mock data
    text_res = {'score': 80, 'issues': []}
    vision_res = {'overall_score': 90, 'detections': []}
    ethics_score = 85
    
    pdf_bytes = gen.generate_pdf(text_res, vision_res, ethics_score)
    print(f"Result type: {type(pdf_bytes)}")
    print(f"Is bytes: {isinstance(pdf_bytes, bytes)}")
    print(f"Length: {len(pdf_bytes)}")
    
except Exception as e:
    print(f"Error: {e}")
