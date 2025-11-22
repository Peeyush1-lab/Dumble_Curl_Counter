import cv2
import math as m
from mediapipe.python.solutions import pose,drawing_utils

class PoseDectection():

    def __init__(self,Detectconf=0.5,TrackConf=0.5):
        self.my_pose = pose.Pose(min_detection_confidence=Detectconf,min_tracking_confidence=TrackConf)

    def FindPose(self,frame,draw=True):
        rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        self.result = self.my_pose.process(rgb)
        if self.result.pose_landmarks:
                if draw:
                    drawing_utils.draw_landmarks(frame,self.result.pose_landmarks,pose.POSE_CONNECTIONS,connection_drawing_spec=drawing_utils.DrawingSpec((0,255,0)))
        return frame

    def FindPosition(self,frame,draw=False):
        self.lmlist = []
        if self.result.pose_landmarks:
            h,w = frame.shape[:2]
            for id,lmpose in enumerate(self.result.pose_landmarks.landmark):
                px,py = int(w*lmpose.x),int(h*lmpose.y)
                if draw:
                    cv2.circle(frame,(px,py),7,(0,255,0),-1)
                self.lmlist.append([id,px,py])
        return self.lmlist

    def GetAngle(self,frame,p1,p2,p3):

        x1,y1 = self.lmlist[p1][1:]
        x2,y2 = self.lmlist[p2][1:]
        x3,y3 = self.lmlist[p3][1:]

        Angle = m.degrees(m.atan2(y3-y2,x3-x2) - m.atan2(y1-y2,x1-x2))
        if Angle < 0:
            Angle += 360
        cv2.line(frame,(x3,y3),(x2,y2),(255,255,255),2)
        cv2.line(frame,(x1,y1),(x2,y2),(255,255,255),2)

        cv2.circle(frame,(x1,y1),8,(0,0,255),-1)
        cv2.circle(frame,(x1,y1),12,(0,0,255),2)
        cv2.circle(frame,(x2,y2),8,(0,0,255),-1)
        cv2.circle(frame,(x2,y2),12,(0,0,255),2)
        cv2.circle(frame,(x3,y3),8,(0,0,255),-1)
        cv2.circle(frame,(x3,y3),12,(0,0,255),2)

        cv2.putText(frame,f"{int(Angle)}",(x2+20,y2+30),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,0,144),2)

        return Angle


def main():

    my_pose = PoseDectection(0.6,0.6)
    cap = cv2.VideoCapture(0)

    while True:

        success,frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame,1)
        my_pose.FindPose(frame)
        lm = my_pose.FindPosition(frame)
        # if lm:
        #     print(lm[20])
        cv2.imshow("Pose Detection",frame)
        if cv2.waitKey(1) & 255 == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()