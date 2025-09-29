from PIL import Image
import os

for number in range(5):
    image = Image.open(f'photo_{number}.jpg')
    file_path = f"photo_end_{number}"
    if not os.path.isdir(file_path):
        os.mkdir(file_path)
    vk_image = image.resize((1400, 1000))
    vk_image.save(f"{file_path}/vk.png", "png")
    instagram_image = image.resize((1080, 1080))
    coordinates = (10, 0, instagram_image.width-10, instagram_image.height)
    instagram_image = instagram_image.crop(coordinates)
    instagram_image.save(f"{file_path}/inst.png", "png")
    facebook_image = image.resize((1200, 628))
    facebook_image.save(f"{file_path}/facebook.png" , "png")



