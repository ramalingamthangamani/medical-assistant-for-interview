"""
Create application icon for Medical Assistant
"""
from PIL import Image, ImageDraw, ImageFont
import os


def create_medical_icon():
    """Create a medical-themed icon"""
    # Create a 64x64 image with transparent background
    size = 64
    image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # Draw a medical cross in blue
    cross_color = (59, 130, 246, 255)  # Blue color #3b82f6
    bg_color = (248, 250, 252, 255)    # Light background #f8fafc
    
    # Draw background circle
    margin = 4
    draw.ellipse([margin, margin, size-margin, size-margin], fill=bg_color, outline=cross_color, width=2)
    
    # Draw medical cross
    cross_width = 6
    cross_length = size // 2
    center_x = size // 2
    center_y = size // 2
    
    # Vertical bar of cross
    draw.rectangle([
        center_x - cross_width//2, 
        center_y - cross_length//2,
        center_x + cross_width//2, 
        center_y + cross_length//2
    ], fill=cross_color)
    
    # Horizontal bar of cross
    draw.rectangle([
        center_x - cross_length//2, 
        center_y - cross_width//2,
        center_x + cross_length//2, 
        center_y + cross_width//2
    ], fill=cross_color)
    
    return image


def create_app_icon():
    """Create and save application icon"""
    try:
        # Create the base icon
        icon = create_medical_icon()
        
        # Save as ICO file (Windows icon format)
        icon_path = os.path.join(os.path.dirname(__file__), '..', '..', 'medical_assistant.ico')
        icon.save(icon_path, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
        
        print(f"✅ Icon created successfully: {icon_path}")
        return icon_path
        
    except Exception as e:
        print(f"❌ Failed to create icon: {e}")
        return None


if __name__ == "__main__":
    create_app_icon()
