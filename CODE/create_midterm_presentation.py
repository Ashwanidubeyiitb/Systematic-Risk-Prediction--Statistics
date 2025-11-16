"""
Python script to create PowerPoint presentation from midterm report LaTeX file.
Generates slides with dark theme, math equations, and figures.

Requirements:
    pip install python-pptx matplotlib pillow numpy

Usage:
    python create_midterm_presentation.py
"""

import re
import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import mathtext
import numpy as np
from PIL import Image

# Configuration
BASE_DIR = Path(__file__).parent.parent
LATEX_FILE = BASE_DIR / "PAPER" / "midterm_stage1_report.tex"
FIGURES_DIR = BASE_DIR / "FIGURES"
PAPER_FIGURES_DIR = BASE_DIR / "PAPER"
OUTPUT_PPTX = BASE_DIR / "PAPER" / "Midterm_Presentation.pptx"

# Dark theme colors
BG_COLOR = RGBColor(30, 30, 40)  # Dark blue-gray
TEXT_COLOR = RGBColor(240, 240, 240)  # Light gray
ACCENT_COLOR = RGBColor(100, 150, 255)  # Light blue
HEADING_COLOR = RGBColor(150, 200, 255)  # Brighter blue

def extract_latex_content():
    """Extract structured content from LaTeX file."""
    with open(LATEX_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    sections = []
    section_pattern = r'\\section\{([^}]+)\}'
    subsection_pattern = r'\\subsection\{([^}]+)\}'
    
    current_section = None
    current_subsection = None
    in_itemize = False
    current_items = []
    
    lines = content.split('\n')
    for i, line in enumerate(lines):
        line_stripped = line.strip()
        
        # Skip comments and certain commands
        if line_stripped.startswith('%') or not line_stripped:
            continue
        if any(cmd in line_stripped for cmd in ['\\begin{titlepage}', '\\end{titlepage}', 
                                                 '\\newpage', '\\tableofcontents', 
                                                 '\\begin{thebibliography}', '\\end{thebibliography}',
                                                 '\\bibliographystyle', '\\bibitem']):
            continue
        
        # Section
        sec_match = re.match(section_pattern, line_stripped)
        if sec_match:
            if current_section:
                sections.append(current_section)
            current_section = {
                'title': sec_match.group(1),
                'subsections': [],
                'content': []
            }
            current_subsection = None
            continue
        
        # Subsection
        subsec_match = re.match(subsection_pattern, line_stripped)
        if subsec_match:
            if current_section:
                if current_subsection and current_items:
                    current_subsection['content'].extend(current_items)
                    current_items = []
                current_subsection = {
                    'title': subsec_match.group(1),
                    'content': []
                }
                current_section['subsections'].append(current_subsection)
            continue
        
        # Handle itemize
        if '\\begin{itemize}' in line_stripped:
            in_itemize = True
            continue
        if '\\end{itemize}' in line_stripped:
            in_itemize = False
            if current_subsection and current_items:
                current_subsection['content'].extend(current_items)
                current_items = []
            continue
        
        # Content
        if current_section and line_stripped:
            # Clean LaTeX commands
            clean_line = line_stripped
            clean_line = re.sub(r'\\textbf\{([^}]+)\}', r'\1', clean_line)
            clean_line = re.sub(r'\\textit\{([^}]+)\}', r'\1', clean_line)
            clean_line = re.sub(r'\\cite\{[^}]+\}', '', clean_line)
            clean_line = re.sub(r'\\ref\{[^}]+\}', '', clean_line)
            clean_line = re.sub(r'\\label\{[^}]+\}', '', clean_line)
            clean_line = re.sub(r'\\vspace\{[^}]+\}', '', clean_line)
            clean_line = clean_line.strip()
            
            if clean_line and len(clean_line) > 2:
                if '\\item' in clean_line:
                    item_text = clean_line.replace('\\item', '').strip()
                    if item_text:
                        current_items.append(item_text)
                elif not in_itemize:
                    if current_subsection:
                        current_subsection['content'].append(clean_line)
                    else:
                        current_section['content'].append(clean_line)
    
    if current_section:
        sections.append(current_section)
    
    return sections

def find_figure_path(fig_name):
    """Find figure file path."""
    # Clean figure name
    fig_name = fig_name.replace('fig_', '').replace('_', '')
    
    # Try different patterns
    patterns = [
        f"fig_{fig_name}",
        fig_name,
        f"fig_{fig_name.replace('_', '')}"
    ]
    
    for pattern in patterns:
        for ext in ['.jpg', '.png', '.jpeg']:
            for dir_path in [FIGURES_DIR, PAPER_FIGURES_DIR]:
                fig_path = dir_path / f"{pattern}{ext}"
                if fig_path.exists():
                    return fig_path
                # Try with underscores
                fig_path = dir_path / f"{pattern.replace('', '_')}{ext}"
                if fig_path.exists():
                    return fig_path
    
    # Try direct match from known figures
    known_figures = {
        'rmt_concept': 'fig_rmt_concept.png',
        'knowledge_graph_schema': 'fig_knowledge_graph_schema.png',
        'data_collection_framework': 'fig_data_collection_framework.png',
        'multilayer_architecture': 'fig_multilayer_architecture.png'
    }
    
    for key, filename in known_figures.items():
        if key in fig_name.lower():
            for dir_path in [FIGURES_DIR, PAPER_FIGURES_DIR]:
                fig_path = dir_path / filename
                if fig_path.exists():
                    return fig_path
    
    return None

def add_title_slide(prs, title):
    """Add title slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR
    
    # Title
    left = Inches(0.5)
    top = Inches(2)
    width = Inches(9)
    height = Inches(1.5)
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.text = title
    tf.paragraphs[0].font.size = Pt(36)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = HEADING_COLOR
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Subtitle
    top2 = Inches(4)
    height2 = Inches(1)
    txBox2 = slide.shapes.add_textbox(left, top2, width, height2)
    tf2 = txBox2.text_frame
    tf2.text = "BS Project - II | EC 497"
    tf2.paragraphs[0].font.size = Pt(20)
    tf2.paragraphs[0].font.color.rgb = TEXT_COLOR
    tf2.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    p2 = tf2.add_paragraph()
    p2.text = "Ashwani Dubey (22B3024)"
    p2.font.size = Pt(18)
    p2.font.color.rgb = TEXT_COLOR
    p2.alignment = PP_ALIGN.CENTER
    
    p3 = tf2.add_paragraph()
    p3.text = "Prof. Puja Padhi | Department of Economics, IIT Bombay"
    p3.font.size = Pt(16)
    p3.font.color.rgb = TEXT_COLOR
    p3.alignment = PP_ALIGN.CENTER

def add_content_slide(prs, title, content_items, is_heading=False):
    """Add content slide with bullet points."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR
    
    # Title
    left_title = Inches(0.5)
    top_title = Inches(0.3)
    width_title = Inches(9)
    height_title = Inches(0.8)
    txBox_title = slide.shapes.add_textbox(left_title, top_title, width_title, height_title)
    tf_title = txBox_title.text_frame
    tf_title.text = title
    tf_title.paragraphs[0].font.size = Pt(32 if is_heading else 28)
    tf_title.paragraphs[0].font.bold = True
    tf_title.paragraphs[0].font.color.rgb = HEADING_COLOR if is_heading else ACCENT_COLOR
    tf_title.paragraphs[0].alignment = PP_ALIGN.LEFT
    
    # Content
    if content_items:
        left_content = Inches(0.8)
        top_content = Inches(1.5)
        width_content = Inches(8.5)
        height_content = Inches(5)
        txBox_content = slide.shapes.add_textbox(left_content, top_content, width_content, height_content)
        tf_content = txBox_content.text_frame
        tf_content.word_wrap = True
        
        for i, item in enumerate(content_items[:7]):  # Limit items per slide
            if i == 0:
                p = tf_content.paragraphs[0]
            else:
                p = tf_content.add_paragraph()
            
            # Clean item
            clean_item = item.strip()
            if not clean_item.startswith('•'):
                clean_item = f"• {clean_item}"
            
            p.text = clean_item
            p.font.size = Pt(16)
            p.font.color.rgb = TEXT_COLOR
            p.space_after = Pt(10)
            p.level = 0
        
        return len(content_items) > 7  # Return if more items remain
    
    return False

def add_figure_slide(prs, title, fig_name, caption=None):
    """Add slide with figure."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR
    
    # Title
    if title:
        left_title = Inches(0.5)
        top_title = Inches(0.2)
        width_title = Inches(9)
        height_title = Inches(0.6)
        txBox_title = slide.shapes.add_textbox(left_title, top_title, width_title, height_title)
        tf_title = txBox_title.text_frame
        tf_title.text = title
        tf_title.paragraphs[0].font.size = Pt(24)
        tf_title.paragraphs[0].font.bold = True
        tf_title.paragraphs[0].font.color.rgb = ACCENT_COLOR
        tf_title.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Find and add figure
    fig_path = find_figure_path(fig_name)
    if fig_path and fig_path.exists():
        try:
            img = Image.open(fig_path)
            # Calculate size to fit
            slide_width_px = 960
            slide_height_px = 540
            img_width, img_height = img.size
            
            ratio = min(slide_width_px/img_width, slide_height_px/img_height) * 0.9
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)
            
            img_resized = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Save temp
            temp_path = BASE_DIR / "temp_fig.png"
            img_resized.save(temp_path)
            
            # Add to slide
            left_img = Inches(0.5)
            top_img = Inches(1.2 if title else 0.5)
            slide.shapes.add_picture(str(temp_path), left_img, top_img, 
                                   width=Inches(9), height=Inches(5))
            
            # Remove temp
            if temp_path.exists():
                temp_path.unlink()
        except Exception as e:
            print(f"Warning: Could not add figure {fig_name}: {e}")
    else:
        print(f"Warning: Figure not found: {fig_name}")
    
    # Caption
    if caption:
        left_cap = Inches(0.5)
        top_cap = Inches(6.5)
        width_cap = Inches(9)
        height_cap = Inches(0.5)
        txBox_cap = slide.shapes.add_textbox(left_cap, top_cap, width_cap, height_cap)
        tf_cap = txBox_cap.text_frame
        tf_cap.text = caption
        tf_cap.paragraphs[0].font.size = Pt(12)
        tf_cap.paragraphs[0].font.color.rgb = TEXT_COLOR
        tf_cap.paragraphs[0].alignment = PP_ALIGN.CENTER

def create_presentation():
    """Main function to create presentation."""
    print("Creating PowerPoint presentation from midterm report...")
    print(f"Reading LaTeX file: {LATEX_FILE}")
    
    if not LATEX_FILE.exists():
        print(f"Error: LaTeX file not found at {LATEX_FILE}")
        return
    
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Extract content
    sections = extract_latex_content()
    print(f"Extracted {len(sections)} sections")
    
    # Title slide
    add_title_slide(prs, "Systemic Risk Analysis in Indian Financial Markets\nusing Multi-Layer Networks and Knowledge Graphs")
    
    # Overview slide
    add_content_slide(prs, "Outline", [
        "Introduction and Research Questions",
        "Literature Review",
        "Data and Variables",
        "Methodology: RMT, Networks, Knowledge Graphs",
        "Summary"
    ], is_heading=True)
    
    # Process sections
    for section in sections:
        sec_title = section['title']
        
        # Skip certain sections
        if sec_title in ['Conclusion', 'References', 'List of Abbreviations']:
            continue
        
        print(f"Processing section: {sec_title}")
        
        # Section heading slide
        add_content_slide(prs, sec_title, [], is_heading=True)
        
        # Process subsections
        for subsection in section.get('subsections', []):
            sub_title = subsection['title']
            content = subsection.get('content', [])
            
            print(f"  Processing subsection: {sub_title}")
            
            # Check for figure references in content
            content_text = ' '.join(content)
            fig_refs = re.findall(r'fig_[a-z_]+', content_text)
            if fig_refs:
                for fig_ref in set(fig_refs[:2]):  # Max 2 unique figures
                    add_figure_slide(prs, sub_title, fig_ref)
            
            # Add content slides
            if content:
                remaining = True
                content_copy = content.copy()
                slide_num = 1
                while remaining and content_copy:
                    slide_title = sub_title if slide_num == 1 else f"{sub_title} (cont.)"
                    remaining = add_content_slide(prs, slide_title, content_copy)
                    if remaining:
                        content_copy = content_copy[7:]  # Remove processed items
                        slide_num += 1
    
    # Summary slide
    add_content_slide(prs, "Summary", [
        "Framework integrates RMT, multi-layer networks, and Knowledge Graphs",
        "Focus on Indian equity markets (131 NSE stocks, 2010-2024)",
        "Six core macroeconomic variables",
        "Methodology designed for systemic risk detection and interpretability",
        "Next: Implementation and empirical analysis in Stage 2"
    ], is_heading=True)
    
    # Save
    prs.save(OUTPUT_PPTX)
    print(f"\n✓ Presentation saved to: {OUTPUT_PPTX}")
    print(f"✓ Total slides: {len(prs.slides)}")
    print("\nDone!")

if __name__ == "__main__":
    create_presentation()
