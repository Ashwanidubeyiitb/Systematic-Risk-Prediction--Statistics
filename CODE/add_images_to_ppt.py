"""
Add images to existing midterm presentation
"""

from pptx import Presentation
from pptx.util import Inches
import os

# Load existing presentation
prs = Presentation('../PAPER/Midterm_Stage1_Presentation_22B3024.pptx')

# Image paths
images = {
    6: '../FIGURES/fig_data_collection_framework.png',  # Data slide
    7: '../FIGURES/fig_rmt_concept.png',  # RMT slide
    8: '../FIGURES/fig_network_metrics.png',  # Network slide
    9: '../FIGURES/fig_multilayer_architecture.png',  # Multi-layer slide
    10: '../FIGURES/fig_knowledge_graph_schema.png',  # KG slide
    13: '../FIGURES/fig_stage2_timeline.png',  # Timeline slide
}

print("Adding images to presentation...")

for slide_idx, img_path in images.items():
    if os.path.exists(img_path):
        slide = prs.slides[slide_idx - 1]  # 0-indexed
        
        # Add image in the middle-bottom area
        left = Inches(1.5)
        top = Inches(4.5)
        height = Inches(2.5)
        
        slide.shapes.add_picture(img_path, left, top, height=height)
        print(f"✓ Added image to Slide {slide_idx}")
    else:
        print(f"✗ Image not found: {img_path}")

# Save updated presentation
output_path = '../PAPER/Midterm_Stage1_Presentation_22B3024_with_images.pptx'
prs.save(output_path)

print(f"\n✅ Presentation saved: {output_path}")
print(f"📊 Images added to {len(images)} slides")

