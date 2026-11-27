from PIL import Image
im = Image.open('logo.jpg').convert('RGB')
for n in (180, 192, 512): im.resize((n, n), Image.LANCZOS).save('_site/icon-%d.png' % n)
c = im.getpixel((3, 3)); bg = Image.new('RGB', (512, 512), c); bg.paste(im.resize((410, 410), Image.LANCZOS), (51, 51)); bg.save('_site/icon-maskable-512.png')
