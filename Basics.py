import cv2

#reading the image
color=cv2.imread("pika.png",cv2.IMREAD_COLOR)


#print(color)

#displaying the image
cv2.imshow("Pika",color)

cv2.waitKey(0)

#reading the image and turining it gray
graypika=cv2.imread("pika.png",cv2.IMREAD_GRAYSCALE)

#displaying the gray image
cv2.imshow("Pika",graypika)

cv2.waitKey(0)

#save a image

saving=cv2.imwrite("graypika.png",graypika)

print(saving)