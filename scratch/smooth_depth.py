from PIL import Image, ImageFilter

depth_user = Image.open(r'C:\Users\Hp\Downloads\depth_raghav.webp').convert('L')
# Resize to 512x512
depth_smooth = depth_user.resize((512, 512), Image.Resampling.LANCZOS)
# Smooth Gaussian blur to blend facial features into a continuous head volume
depth_smooth = depth_smooth.filter(ImageFilter.GaussianBlur(radius=6))
depth_scaled = depth_smooth.point(lambda p: int(p * 0.72))
depth_scaled.convert('RGB').save('gl/textures/head/webp/depth.webp', 'WEBP', quality=95)
print("Updated depth.webp with radius 6 blur")
