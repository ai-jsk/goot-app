from PIL import Image, ImageDraw, ImageFont
import math

def create_countdown_icon(output_path, size=256):
    # Create transparent background
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a circular background with gradient effect
    center = size // 2
    radius = size // 2 - 10
    
    # Draw outer circle (gold)
    draw.ellipse(
        [center - radius, center - radius, center + radius, center + radius],
        fill=(255, 215, 0, 255),  # Gold
        outline=(255, 215, 0, 255)
    )
    
    # Draw inner circle (darker, for depth)
    inner_radius = radius - 15
    draw.ellipse(
        [center - inner_radius, center - inner_radius, 
         center + inner_radius, center + inner_radius],
        fill=(40, 40, 45, 255),  # Dark gray
        outline=None
    )
    
    # Draw clock hands
    # Hour hand (pointing to 10)
    hour_angle = math.radians(-60)  # 10 o'clock
    hour_length = inner_radius * 0.5
    hour_x = center + hour_length * math.sin(hour_angle)
    hour_y = center - hour_length * math.cos(hour_angle)
    draw.line([(center, center), (hour_x, hour_y)], fill=(255, 215, 0, 255), width=8)
    
    # Minute hand (pointing to 2)
    minute_angle = math.radians(60)  # 2 o'clock
    minute_length = inner_radius * 0.7
    minute_x = center + minute_length * math.sin(minute_angle)
    minute_y = center - minute_length * math.cos(minute_angle)
    draw.line([(center, center), (minute_x, minute_y)], fill=(255, 215, 0, 255), width=6)
    
    # Draw center dot
    dot_radius = 8
    draw.ellipse(
        [center - dot_radius, center - dot_radius, 
         center + dot_radius, center + dot_radius],
        fill=(255, 215, 0, 255)
    )
    
    # Draw 12, 3, 6, 9 markers
    marker_radius = inner_radius - 10
    for i in [0, 3, 6, 9]:
        angle = math.radians(i * 30 - 90)
        x = center + marker_radius * math.cos(angle)
        y = center + marker_radius * math.sin(angle)
        draw.ellipse([x-3, y-3, x+3, y+3], fill=(255, 215, 0, 255))
    
    img.save(output_path, "PNG")
    print(f"Icon created: {output_path}")

if __name__ == "__main__":
    create_countdown_icon("ui/icon.png")
