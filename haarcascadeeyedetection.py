import cv2
from numpy import test
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
test1 = cv2.imread("stephcurry1.jpg",0)
test2 = cv2.imread("stephcurry2.png",0)
test3 = cv2.imread("stephcurry3.jpg",0)
test4 = cv2.imread("sbnd.jpg",0)
test5 = cv2.imread("agg.jpg",0)
test6 = cv2.imread("adc.jpg",0)
eyelist = eye_cascade.detectMultiScale(test3, 1.1,4)
print(eyelist)
for (x,y,w,h) in eyelist:
    cv2.rectangle(test3,(x,y),(x+w,y+h),(255,0,0),3)
    cv2.imshow("eyedetected",test3)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
