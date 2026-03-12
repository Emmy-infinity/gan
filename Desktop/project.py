import cv2 as cv
a=cv.imread('emmy.jpeg')
cv.resize(a,(0.1,0.1))
while True:
    cv.imwrite(a,"emmy.jpeg")
    #cv.imshow('a' ,a)
    cv.waitKey(0)
    
    


