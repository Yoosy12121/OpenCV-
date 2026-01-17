import cv2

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