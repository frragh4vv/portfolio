from PIL import Image

# Load original backup vs user textures
alpha_orig = Image.open('gl/textures/head/backup_prior_to_new_maps/alpha.webp')
alpha_user = Image.open(r'C:\Users\Hp\Downloads\alpha.raghav.webp')

depth_orig = Image.open('gl/textures/head/backup_prior_to_new_maps/depth.webp')
depth_user = Image.open(r'C:\Users\Hp\Downloads\depth_raghav.webp')

normal_orig = Image.open('gl/textures/head/backup_prior_to_new_maps/normal.webp')
normal_user = Image.open(r'C:\Users\Hp\Downloads\normal.raghav.webp')

diffuse = Image.open('gl/textures/head/webp/diffuse.webp')

print("--- Alpha Analysis ---")
print("Orig alpha extrema:", alpha_orig.getextrema())
print("User alpha extrema:", alpha_user.getextrema())

print("--- Depth Analysis ---")
print("Orig depth size:", depth_orig.size, "extrema:", depth_orig.getextrema())
print("User depth size:", depth_user.size, "extrema:", depth_user.getextrema())

print("--- Normal Analysis ---")
print("Orig normal extrema:", normal_orig.getextrema())
print("User normal extrema:", normal_user.getextrema())
