from PIL import Image
import os

dl_dir = r'C:\Users\Hp\Downloads'
head_dir = r'gl\textures\head\webp'

diffuse = Image.open(os.path.join(head_dir, 'diffuse.webp'))
alpha_new = Image.open(os.path.join(dl_dir, 'alpha.raghav.webp'))
depth_new = Image.open(os.path.join(dl_dir, 'depth_raghav.webp'))
normal_new = Image.open(os.path.join(dl_dir, 'normal.raghav.webp'))

print('Diffuse size:', diffuse.size, 'mode:', diffuse.mode)
print('New Alpha size:', alpha_new.size, 'mode:', alpha_new.mode)
print('New Depth size:', depth_new.size, 'mode:', depth_new.mode)
print('New Normal size:', normal_new.size, 'mode:', normal_new.mode)

# Check bounding boxes of non-black/non-transparent areas
def get_bbox_gray(img):
    gray = img.convert('L')
    # threshold at 10
    thresh = gray.point(lambda p: 255 if p > 10 else 0)
    return thresh.getbbox()

print('Diffuse bbox (alpha channel):', diffuse.split()[-1].getbbox())
print('New Alpha bbox:', get_bbox_gray(alpha_new))
print('New Depth bbox:', get_bbox_gray(depth_new))
print('New Normal bbox (variation from neutral normal 128,128,255):')

# Check center of mass / eye area of diffuse vs new alpha/depth
