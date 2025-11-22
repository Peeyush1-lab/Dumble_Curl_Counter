import cv2
import numpy as np
import Module.PoseDetectionModule as ptm

cap = cv2.VideoCapture("Assets/test.webm")
my_pose = ptm.PoseDectection(0.6,0.6)
direction = 0
Curls = 0
while True:
    # frame = cv2.imread("Assets/image.png")

    success,frame = cap.read()

    if not success:
        break

    frame = cv2.resize(frame,(400,600))
    frame = my_pose.FindPose(frame)
    lmlist = my_pose.FindPosition(frame)

    if len(lmlist) != 0:
        RhandAng = my_pose.GetAngle(frame,12,14,16)

        per = np.interp(RhandAng,(42,88),(0,100))

        if per == 100:
            if direction == 0:
                direction = 1
                Curls += 0.5
        if per == 0:
            if direction == 1:
                direction = 0
                Curls += 0.5
        cv2.rectangle(frame,(0,0),(70,60),(255,255,255),-1)
        cv2.putText(frame,f"{int(Curls)}",(20,40),cv2.FONT_HERSHEY_COMPLEX,1.5,(255,0,0),5)

        cv2.imshow("Push Up Detection",frame)
        if cv2.waitKey(1) & 255 == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()