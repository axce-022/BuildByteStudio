import os
try:
    from PIL import Image, ImageDraw, ImageFont
except Exception as e:
    raise SystemExit('Pillow not installed. Run: python -m pip install pillow')

out_dir = r'C:\Users\\axce7\\Projects\\buildbyestudio\\assets\\images'
os.makedirs(out_dir, exist_ok=True)

BG = (248, 247, 244)
FG = (17, 24, 39)
MUTED = (107, 114, 128)

names = [
  'custom-portrait-hero-minimal-line-art',
  'custom-portrait-couple-minimal-01','custom-portrait-couple-minimal-02','custom-portrait-couple-minimal-03','custom-portrait-couple-minimal-04',
  'custom-portrait-couple-soft-color-01','custom-portrait-couple-soft-color-02','custom-portrait-couple-soft-color-03',
  'custom-portrait-family-soft-color-01','custom-portrait-family-soft-color-02','custom-portrait-family-soft-color-03','custom-portrait-family-soft-color-04','custom-portrait-family-soft-color-05',
  'custom-portrait-family-minimal-01','custom-portrait-family-minimal-02','custom-portrait-family-minimal-03','custom-portrait-family-minimal-04',
  'custom-portrait-solo-minimal-01','custom-portrait-solo-minimal-02','custom-portrait-solo-minimal-03',
  'custom-portrait-pet-minimal-01','custom-portrait-pet-minimal-02','custom-portrait-pet-minimal-03',
  'process-photo-selection','process-sketch-linework','process-final-export',
  'custom-portrait-hero-social','custom-portrait-portfolio-social','custom-portrait-pricing-social',
  'about-buildbytestudio-social','faq-custom-portraits-social','blog-portrait-tips-social','contact-custom-portraits-social',
  'blog-post-choose-photo-social','blog-post-printing-social','blog-post-anniversary-gifts-social','blog-post-line-art-social'
]

def _font(size):
    try:
        return ImageFont.truetype('arial.ttf', size)
    except Exception:
        return ImageFont.load_default()

def gen(name, size):
    w, h = size
    img = Image.new('RGB', size, BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([18,18,w-18,h-18], radius=32, outline=(229,231,235), width=3)
    d.line([int(w*0.18),int(h*0.62),int(w*0.82),int(h*0.38)], fill=(209,213,219), width=6)
    d.arc([int(w*0.18),int(h*0.22),int(w*0.55),int(h*0.68)], start=210, end=350, fill=(156,163,175), width=5)
    d.arc([int(w*0.48),int(h*0.22),int(w*0.84),int(h*0.72)], start=190, end=330, fill=(156,163,175), width=5)

    title = name.replace('-', ' ')
    sub = 'Placeholder image â€” replace with real artwork/photo'

    d.text((40, 40), 'BuildByTestudio', fill=FG, font=_font(18))
    d.text((40, 68), title, fill=FG, font=_font(34))
    d.text((40, 110), sub, fill=MUTED, font=_font(18))

    jpg_path = os.path.join(out_dir, f'{name}.jpg')
    webp_path = os.path.join(out_dir, f'{name}.webp')
    img.save(jpg_path, quality=82, optimize=True)
    img.save(webp_path, quality=78, method=6)

for n in names:
    if n.endswith('social') or 'blog-post' in n:
        gen(n, (1200, 1200))
    else:
        gen(n, (1200, 800))

# favicon/logo placeholders
fav32 = Image.new('RGB', (32,32), (17,24,39))
d = ImageDraw.Draw(fav32)
d.text((7,8), 'B', fill=(249,250,251), font=_font(14))
fav32.save(os.path.join(out_dir, 'favicon-32.png'))

fav192 = Image.new('RGB', (192,192), (17,24,39))
d = ImageDraw.Draw(fav192)
d.text((70,72), 'Bb', fill=(249,250,251), font=_font(44))
fav192.save(os.path.join(out_dir, 'favicon-192.png'))

apple = Image.new('RGB', (180,180), (17,24,39))
d = ImageDraw.Draw(apple)
d.text((60,66), 'Bb', fill=(249,250,251), font=_font(44))
apple.save(os.path.join(out_dir, 'apple-touch-icon.png'))

logo = Image.new('RGBA', (720, 180), (0,0,0,0))
d = ImageDraw.Draw(logo)
d.rounded_rectangle([8,8,712,172], radius=28, fill=(17,24,39,255))
d.text((34,58), 'BuildByTestudio', fill=(249,250,251,255), font=_font(44))
logo.save(os.path.join(out_dir, 'buildbytestudio-logo-primary.png'))

print('Generated placeholders in', out_dir)
