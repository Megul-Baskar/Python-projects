from captcha.image import ImageCaptcha
import random
char = '0123456789abcdefghijklmnopqrstuvwxyz'
text = ' '.join(random.choices(char, k=7))
process = ImageCaptcha(width = 500, height = 200)
image = process.generate_image(text)
final='captcha.png'
image.save(final)
print("FINISH")