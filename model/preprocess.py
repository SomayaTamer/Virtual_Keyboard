import cv2
IMG_WIDTH = 720
IMG_HEIGHT = 540

#resize the frame and convert it to RGB format
def preprocess_frame(frame):
    if frame is None:
        return None
    frame =cv2.resize(frame, (IMG_WIDTH, IMG_HEIGHT))
    frame =cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    return frame
