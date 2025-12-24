import cv2

import mediapipe as mp
cap = cv2.VideoCapture(0) 

mpHands = mp.solutions.hands 

hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils

tipIds= [4,8,12,16,20]
saved_dots = [] 
if not cap.isOpened():
    print("Unable to open camera")
    exit()
cx0=cy0=cx8=cy8=dx=dy=0
while True:
    success, img = cap.read()
    if not success:
        print(" Failed to grab frame")
        break

    img = cv2.flip(img,1)

    imgRGB = cv2.cvtColor(img , cv2.COLOR_BGR2RGB)
    result = hands.process(imgRGB)

    lmList = []

    if(result.multi_hand_landmarks) :
        for handLms in result.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark):
                h,w,c = img.shape
                cx , cy = int(lm.x *w), int (lm.y *h)
                lmList.append([id , cx , cy])
                fingers =[]
                    

                if id == 4 :
                    cx0 = cx
                    cy0 = cy 
                    cv2.circle(img ,(cx,cy ) , 20 ,(0,255,0),cv2.FILLED)
                if id == 8 :
                    cx8 = cx
                    cy8 = cy 
                    cv2.circle(img ,(cx,cy ) , 20 ,(0,255,0),cv2.FILLED)

                
                if len(lmList)==21:
                    if abs( lmList[tipIds[0]][1]-lmList[5][1]) <2  :
                            fingers.append(1)
                    else :
                            fingers.append(0)
                    for tip in range(1,5) :
                        

                        if  lmList[tipIds[tip]][2]< lmList[tipIds[tip]-2][2]:
                            fingers.append(1)
                        else :
                            fingers.append(0)
                              
            print(fingers)        
            totalFingers = fingers.count(1)
            print(totalFingers)
            cv2.putText(img ,str(totalFingers),(30,50),cv2.FONT_HERSHEY_SIMPLEX, 1.5 , (0,0,255))
            if(fingers[2:5].count(0)>2):
                 cv2.line(img, (cx0,cy0), (cx8,cy8), (255,0,0), 6)

            
                 
            mpDraw.draw_landmarks(img , handLms ,mpHands.HAND_CONNECTIONS)
            if len(fingers)==5 and fingers[1] == 1 and sum(fingers) == 1:
                    saved_dots.append((cx8, cy8))
            for (x, y) in saved_dots:
                cv2.circle(img, (x, y), 8, (0, 152, 255), -1)


                
    cv2.imshow('Camera', img)


    if cv2.waitKey(5) & 0xFF == 27: 
        break

cap.release()
cv2.destroyAllWindows()
