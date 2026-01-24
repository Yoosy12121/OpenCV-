import cv2

image3 = cv2.imread("image3.jpg", cv2.IMREAD_COLOR)
image4 = cv2.imread("image4.jpg", cv2.IMREAD_COLOR)

cv2.imshow("Image3", image3)
cv2.waitKey(0)
cv2.imshow("Image4", image4)
cv2.waitKey(0)


resizeimage3=cv2.resize(image3,(800,350))

cv2.imshow("Image",resizeimage3)
cv2.waitKey(0)

resizeimage4=cv2.resize(image4,(800,350))

cv2.imshow("Image",resizeimage4)
cv2.waitKey(0)


addedimage = cv2.add(resizeimage3, resizeimage4)
cv2.imshow("Added Image", addedimage)
cv2.waitKey(0)


grayimage3 = cv2.imread("image3.jpg", cv2.IMREAD_GRAYSCALE)
cv2.imshow("Gray Image", grayimage3)
cv2.waitKey(0)

