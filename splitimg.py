from PIL import Image

image = Image.open('fakeid.jpg')

width, height = image.size

head = image.crop((0,100,width,height//2-50))
head.save('id_head.jpg')

back = image.crop((0,height//2+50,width,height-100))
back.save('id_back.jpg')
