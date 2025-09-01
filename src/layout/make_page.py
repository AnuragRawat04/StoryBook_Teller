from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import os

def build_page(img_paths, texts, page_num):
    # Create a larger canvas for better layout
    page_width, page_height = 1200, 1600
    page = Image.new("RGB", (page_width, page_height), "white")
    
    # Load font
    try:
        font_path = Path("assets/fonts/arial.ttf")
        font = ImageFont.truetype(str(font_path), 20)
    except:
        font = ImageFont.load_default()
    
    # Panel dimensions and spacing
    panel_width = 350
    panel_height = 280
    text_height = 80
    margin = 40
    gutter = 20  # Space between panels
    
    # Calculate grid positions (2x2 or 2x3 grid)
    cols = 2
    rows = min(3, (len(img_paths) + 1) // 2)  # Max 3 rows, 2 columns
    
    # Starting positions
    start_x = margin
    start_y = margin
    
    for idx, (img_path, text) in enumerate(zip(img_paths, texts)):
        if idx >= 6:  # Maximum 6 panels per page
            break
            
        # Calculate grid position
        col = idx % cols
        row = idx // cols
        
        # Calculate panel position
        x = start_x + col * (panel_width + gutter)
        y = start_y + row * (panel_height + text_height + gutter)
        
        # Load and resize image
        try:
            img = Image.open(img_path)
            img = img.resize((panel_width, panel_height), Image.Resampling.LANCZOS)
            
            # Paste image
            page.paste(img, (x, y))
            
            # Add panel border (optional)
            draw = ImageDraw.Draw(page)
            draw.rectangle([x-2, y-2, x+panel_width+2, y+panel_height+2], 
                         outline="black", width=2)
            
            # Add text below panel with word wrapping
            text_y = y + panel_height + 10
            wrapped_text = wrap_text(text, font, panel_width - 10)
            
            for line_idx, line in enumerate(wrapped_text):
                line_y = text_y + line_idx * 25
                draw.text((x + 5, line_y), line, font=font, fill="black")
                
        except Exception as e:
            print(f"Error processing panel {idx}: {e}")
    
    # Add page number
    draw = ImageDraw.Draw(page)
    page_text = f"Page {page_num}"
    draw.text((page_width - 100, page_height - 30), page_text, font=font, fill="gray")
    
    # Save page
    out_dir = f"data/images/page_{page_num}"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/page.png"
    page.save(out_path)
    return out_path

def wrap_text(text, font, max_width):
    """Wrap text to fit within specified width"""
    words = text.split()
    lines = []
    current_line = []
    
    for word in words:
        # Test if adding this word exceeds max width
        test_line = ' '.join(current_line + [word])
        bbox = font.getbbox(test_line)
        text_width = bbox[2] - bbox[0]
        
        if text_width <= max_width or not current_line:
            current_line.append(word)
        else:
            lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return lines[:3]  # Limit to 3 lines per panel
