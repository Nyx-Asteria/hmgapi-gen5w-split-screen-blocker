#!/usr/bin/env python3
"""Approved split squircle artwork; deterministic vector rasterization."""
from pathlib import Path
from io import BytesIO
import cairosvg
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent
S=4
def glyph(size):
    return Image.open(BytesIO(cairosvg.svg2png(url=str(root/"glyph.svg"),output_width=size*S,output_height=size*S))).convert("RGBA")
icon=Image.new("RGBA",(256*S,256*S))
icon.alpha_composite(glyph(224),(16*S,16*S))
icon.resize((256,256),Image.Resampling.LANCZOS).save(root/"icon.png")
tile=Image.new("RGBA",(600*S,200*S),"#182A25")
tile.alpha_composite(glyph(144),(30*S,28*S))
layer=Image.new("RGBA",tile.size)
d=ImageDraw.Draw(layer)
font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",46*S)
for label,y,color in [("Split Screen",76,"#E5F5E8"),("Blocker",124,"#A2E3B0")]:
    d.text((210*S,y*S),label,font=font,anchor="lm",fill=color,stroke_width=S//2,stroke_fill=color)
b=layer.getbbox()
block=layer.crop(b)
tile.alpha_composite(block,(b[0],(tile.height-block.height)//2))
tile.resize((600,200),Image.Resampling.LANCZOS).convert("RGB").save(root/"tile.png")
