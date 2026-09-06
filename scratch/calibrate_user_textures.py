from PIL import Image, ImageFilter
import os

# 1. Exact Alpha from Diffuse
diffuse = Image.open('gl/textures/head/webp/diffuse.webp')
alpha_exact = diffuse.split()[-1].convert('RGB')
alpha_exact.save('gl/textures/head/webp/alpha.webp', 'WEBP', quality=95)
print("Saved exact matching alpha.webp")

# 2. Smooth / Calibrate Depth Map
# The original depth map was 512x512, smooth gradient, max value ~190
depth_user = Image.open(r'C:\Users\Hp\Downloads\depth_raghav.webp').convert('L')
# Resize to 512x512 with smooth box/lanczos and apply slight Gaussian blur to eliminate mesh spikes
depth_smooth = depth_user.resize((512, 512), Image.Resampling.LANCZOS)
depth_smooth = depth_smooth.filter(ImageFilter.GaussianBlur(radius=3))
# Scale intensity to max 190 to match original depth range
depth_scaled = depth_smooth.point(lambda p: int(p * (190.0 / 255.0)))
depth_scaled.convert('RGB').save('gl/textures/head/webp/depth.webp', 'WEBP', quality=95)
print("Saved calibrated depth.webp")

# 3. Calibrate Normal Map
# Ensure Blue channel stays in [140, 255] and tone down extreme red/green deltas
norm_user = Image.open(r'C:\Users\Hp\Downloads\normal.raghav.webp').convert('RGB')
r, g, b = norm_user.split()
# Blend red & green toward neutral 128 (soften harsh normal displacement)
r = r.point(lambda p: int(128 + (p - 128) * 0.4))
g = g.point(lambda p: int(128 + (p - 128) * 0.4))
b = b.point(lambda p: int(160 + (p / 255.0) * 95))
norm_calibrated = Image.merge('RGB', (r, g, b))
norm_calibrated.save('gl/textures/head/webp/normal.webp', 'WEBP', quality=95)
print("Saved calibrated normal.webp")
