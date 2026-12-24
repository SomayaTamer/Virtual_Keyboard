
import mediapipe as mp

class HandTracker:

    def __init__(self, max_hands=1, detection_confidence=0.7,
                 tracking_confidence=0.7):

        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

    def detect_hands(self, frame):
        if frame is None:return None
        return self.hands.process(frame)

    def get_hand_landmarks(self, results):
        if results and results.multi_hand_landmarks:
            return results.multi_hand_landmarks[0]
        return None

    def draw_landmarks(self, frame, results):
        if results and results.multi_hand_landmarks:

            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,self.mp_hands.HAND_CONNECTIONS)

        return frame

    def close(self):
        self.hands.close()
