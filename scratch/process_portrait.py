from PIL import Image, ImageFilter
import math

src_path = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\.user_uploaded\media_1788712133070.png'
im = Image.open(src_path).convert('RGB')
w, h = im.size

# Square crop centered around Raghav:
# x center = 512, y = 0 to 526
crop_size = 526
left = max(0, 512 - crop_size // 2)
right = left + crop_size
cropped = im.crop((left, 0, right, crop_size))
cw, ch = cropped.size

# Sample background colors from top corners
bg_r = 199.0
bg_g = 198.0
bg_b = 199.0

# Create alpha mask
mask = Image.new('L', (cw, ch), 0)
mask_pixels = mask.load()
crop_pixels = cropped.load()

for y in range(ch):
    for x in range(cw):
        r, g, b = crop_pixels[x, y]
        # Distance from background color
        diff = math.sqrt((r - bg_r)**2 + (g - bg_g)**2 + (b - bg_b)**2)
        
        # In the top portion and side edges, if diff is small, it's background
        if diff < 16:
            alpha = 0
        elif diff < 28:
            alpha = int(255 * (diff - 16) / 12)
        else:
            alpha = 255
        mask_pixels[x, y] = alpha

# Smooth the mask for a soft organic edge
mask = mask.filter(ImageFilter.GaussianBlur(radius=1.5))

# Apply alpha to cropped
rgba_cropped = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
cropped_rgb = cropped.convert('RGBA')
rgba_cropped.paste(cropped_rgb, (0, 0), mask=mask)

# Upscale to 2048x2048 with high quality Lanczos
final_diffuse = rgba_cropped.resize((2048, 2048), Image.Resampling.LANCZOS)
diffuse_out = r'd:\Raghav\coding\landonorris\gl\textures\head\webp\diffuse.webp'
final_diffuse.save(diffuse_out, 'WEBP', quality=95)
print('Saved diffuse.webp (2048x2048 RGBA)')

# Create calibrated depth map (white for face/nose, mid for body/suit, black for transparent background)
depth = Image.new('L', (2048, 2048), 0)
depth_pixels = depth.load()
final_mask = final_diffuse.split()[3]
fmask_pixels = final_mask.load()

for y in range(2048):
    # normalized y from 0 to 1
    ny = y / 2048.0
    for x in range(2048):
        a = fmask_pixels[x, y]
        if a < 10:
            depth_pixels[x, y] = 0
        else:
            # Face is around y=500 to 1200, center x=1024
            nx = (x - 1024) / 1024.0
            dist_sq = nx*nx + (ny - 0.45)**2
            face_bump = max(0.0, 1.0 - math.sqrt(dist_sq) * 2.2)
            val = int((0.4 + 0.55 * face_bump) * (a / 255.0) * 255)
            depth_pixels[x, y] = min(255, val)

depth = depth.filter(ImageFilter.GaussianBlur(radius=8))
depth_out = r'd:\Raghav\coding\landonorris\gl\textures\head\webp\depth.webp'
depth.save(depth_out, 'WEBP', quality=90)
print('Saved depth.webp (2048x2048 L)')

# Also save alpha.webp
final_mask.save(r'd:\Raghav\coding\landonorris\gl\textures\head\webp\alpha.webp', 'WEBP', quality=95)
print('Saved alpha.webp')
