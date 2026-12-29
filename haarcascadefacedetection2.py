import cv2
from numpy import test
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
test1 = cv2.imread("stephcurry1.jpg",0)
test2 = cv2.imread("stephcurry2.png",0)
test3 = cv2.imread("stephcurry3.jpg",0)
test4 = cv2.imread("sbnd.jpg",0)
test5 = cv2.imread("agg.jpg",0)
test6 = cv2.imread("adc.jpg",0)
facelist = face_cascade.detectMultiScale(test6, 1.1,4)
print(facelist)
for (x,y,w,h) in facelist:
    cv2.rectangle(test6,(x,y),(x+w,y+h),(255,0,0),3)
    cv2.imshow("facedetected",test6)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
