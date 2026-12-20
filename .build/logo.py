from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import io
import pymupdf
with pymupdf.open('favicon.svg') as icon:
    pix = icon[0].get_pixmap(matrix=pymupdf.Matrix(2.45,2.45),alpha=True)
    image = Image.new('RGBA',(1000,215))
    image.alpha_composite(Image.open(io.BytesIO(pix.tobytes('png'))),(12,16))
draw = ImageDraw.Draw(image)
bold = ImageFont.truetype(r'C:\Windows\Fonts\bahnschrift.ttf',79)
bold.set_variation_by_name('Bold')
subtitle = ImageFont.truetype(r'C:\Windows\Fonts\seguisb.ttf',22)
draw.text((200,115),'ModelTeX',font=bold,fill='#1B2540',anchor='ls')
draw.text((200+bold.getlength('ModelTeX'),115),'-threat',font=bold,fill='#AD5528',anchor='ls')
draw.rounded_rectangle((204,139,252,143),radius=2,fill='#E08A2E')
cursor=267
for letter in 'THREAT MODELING · LaTeX / TikZ':
    draw.text((cursor,149),letter,font=subtitle,fill='#4F5D75',anchor='ls')
    cursor+=subtitle.getlength(letter)+2
ImageOps.expand(image.crop(image.getbbox()),border=16).save('logo.png')
