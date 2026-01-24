import cv2
import numpy as np

image1=cv2.imread("image1.jpg",cv2.IMREAD_COLOR)
image2=cv2.imread("image2.jpg",cv2.IMREAD_COLOR)


cv2.imshow("Image",image1)


cv2.waitKey(0)


cv2.imshow("Image",image2)
cv2.waitKey(0)

#adding the 2 images togethor
combinedimages=cv2.add(image1,image2)

cv2.imshow("Image",combinedimages)
cv2.waitKey(0)

#weighted addition

weightimage=cv2.addWeighted(image1,2,image2,0.5,0)

cv2.imshow("Image",weightimage)
cv2.waitKey(0)

#subtraction
subtractedimage=cv2.subtract(image1,image2)

cv2.imshow("Image",subtractedimage)
cv2.waitKey(0)

#resizing
resizedimage=cv2.resize(image1,(500,250))

cv2.imshow("Image",resizedimage)
cv2.waitKey(0)

#adding a border
borderedimage=cv2.copyMakeBorder(image1,10,10,10,10,cv2.BORDER_CONSTANT,value=(120,100,0))

cv2.imshow("Image",borderedimage)
cv2.waitKey(0)

#another type of border
reflectborderimage=cv2.copyMakeBorder(image1,100,100,100,100,cv2.BORDER_REFLECT)

cv2.imshow("Image",reflectborderimage)
cv2.waitKey(0)

#erosion

pika=cv2.imread("pika.png",cv2.IMREAD_COLOR)
display=cv2.erode(pika,np.ones((5,5)))

cv2.imshow("display",display)
cv2.waitKey(0)

#blurring

blureddisplay=cv2.blur(pika,(17,17))
cv2.imshow("display",blureddisplay)
cv2.waitKey(0)

#edge detection

edgedetection=cv2.Canny(pika,80,180)
cv2.imshow("display",edgedetection)
cv2.waitKey(0)

#rotate a image
rows,colume,channels=pika.shape
rotationdisplay=cv2.getRotationMatrix2D((colume / 2, rows / 2), 45, 1)
display=cv2.warpAffine(pika,rotationdisplay,(colume,rows))

cv2.imshow("display",display)
cv2.waitKey(0)

#converting the colour space
display1=cv2.cvtColor(pika,cv2.COLOR_BGR2HSV)
print(pika[0][0])
print(display1[0][0])
