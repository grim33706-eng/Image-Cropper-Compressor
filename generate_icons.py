# Generate PWA icons as SVG then convert to PNG using Python only
import base64, struct, zlib, os

def create_png(size, bg_color, text_char="✂"):
    """Create a simple PNG icon programmatically"""
    # We'll use a Python-only approach with raw PNG bytes
    # Create a simple colored square with scissors emoji via canvas approach
    # Instead, generate an SVG and save it
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <defs>
    <linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1a1a2e"/>
      <stop offset="100%" style="stop-color:#c8401e"/>
    </linearGradient>
  </defs>
  <rect width="{size}" height="{size}" rx="{size//5}" fill="url(#g)"/>
  <text x="50%" y="58%" font-size="{size//2}" text-anchor="middle" dominant-baseline="middle" fill="white">✂</text>
</svg>'''
    return svg

for size in [192, 512]:
    svg_content = create_png(size, "#1a1a2e")
    with open(f'/home/claude/cropkit-pwa/icons/icon-{size}.svg', 'w') as f:
        f.write(svg_content)
    print(f"Created icon-{size}.svg")

