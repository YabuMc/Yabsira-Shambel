from PIL import Image, ImageDraw, ImageFont
import os

# Create directory if it doesn't exist
os.makedirs('static/images/projects', exist_ok=True)

# Colors for different projects
colors = [
    (37, 99, 235),   # Blue
    (124, 58, 237),  # Purple
    (14, 165, 233),  # Cyan
    (16, 185, 129),  # Green
]

titles = [
    "Portfolio Website",
    "E-commerce API",
    "Data Dashboard",
    "Task Manager"
]

for i in range(4):
    # Create image
    img = Image.new('RGB', (800, 450), color=colors[i])
    draw = ImageDraw.Draw(img)
    
    # Add project number
    draw.text((400, 200), f"Project {i+1}", fill=(255, 255, 255), 
              font=ImageFont.load_default(size=60), anchor="mm")
    
    # Add title
    draw.text((400, 280), titles[i], fill=(255, 255, 255),
              font=ImageFont.load_default(size=30), anchor="mm")
    
    # Save
    img.save(f'static/images/projects/project{i+1}.jpg')
    print(f"Created: static/images/projects/project{i+1}.jpg")

print("\n✅ Placeholder images created!")
