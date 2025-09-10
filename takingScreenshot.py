import PIL
# from PIL import Image
import pyscreenshot

image=pyscreenshot.grab(bbox=(100, 100, 500, 500))
image.show()
image.save("Screenshot.png")

image=pyscreenshot.grab()
image.show()
image.save("Screenshot full page.png")