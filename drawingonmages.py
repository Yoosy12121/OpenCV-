import cv2

image1=cv2.imread("image1.jpg",cv2.IMREAD_COLOR)

#drawing a line
cv2.line(image1,(0,0),(17,15),(230,10,0),5)

cv2.imshow("image",image1)
cv2.waitKey(0)


#drawing a rectangle

cv2.rectangle(image1,(50,60),(170,169),(0,0,0),10)

cv2.imshow("image",image1)
cv2.waitKey(0)

#drawing a rectangle and filling it 

cv2.rectangle(image1,(500,600),(1000,509),(0,0,0),-1000)

cv2.imshow("image",image1)
cv2.waitKey(0)

#drawing a circle

cv2.circle(image1,(300,200),30,(0,0,0),1)

cv2.imshow("image",image1)
cv2.waitKey(0)

#drawing a filled circle 

cv2.circle(image1,(400,300),30,(0,0,0),-111)

cv2.imshow("image",image1)
cv2.waitKey(0)