================================================================================
                    MIDTERM PRESENTATION GENERATOR
================================================================================

This script automatically creates a PowerPoint presentation from the midterm
LaTeX report with dark theme, figures, and proper formatting.

REQUIREMENTS:
------------
Install dependencies:
    pip install python-pptx pillow matplotlib numpy

Or use the main requirements.txt:
    pip install -r requirements.txt

USAGE:
------
1. Navigate to CODE directory:
    cd CODE/

2. Run the script:
    python create_midterm_presentation.py

3. Output will be saved to:
    PAPER/Midterm_Presentation.pptx

FEATURES:
---------
✓ Dark theme (dark blue-gray background, light text)
✓ Automatic extraction of sections and subsections from LaTeX
✓ Figure inclusion (searches FIGURES/ and PAPER/ directories)
✓ Clean bullet points and formatting
✓ Title slide with project details
✓ Outline slide
✓ Summary slide

CUSTOMIZATION:
-------------
Edit create_midterm_presentation.py to adjust:
- Colors (BG_COLOR, TEXT_COLOR, ACCENT_COLOR, HEADING_COLOR)
- Font sizes
- Slide dimensions
- Content limits per slide

NOTES:
------
- The script parses the LaTeX file and extracts structured content
- Figures are automatically resized to fit slides
- Math equations can be added manually or enhanced with LaTeX rendering
- Some complex LaTeX formatting may need manual adjustment in PowerPoint

================================================================================

