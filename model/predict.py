
import math
THUMB_TIP = 4
INDEX_TIP = 8

# Selected from notebook experiments
#PINCH_THRESHOLD = 0.34 / 0.07128257060001571
# which wasnt the ideal when i did the live web came test so i found the ideal to be:
PINCH_THRESHOLD = 0.038

def calculate_distance(hand_landmarks):

    if hand_landmarks is None:return None
    try:
        thumb = hand_landmarks.landmark[THUMB_TIP]
        index = hand_landmarks.landmark[INDEX_TIP]
        distance = math.sqrt((thumb.x - index.x) ** 2 +(thumb.y - index.y) ** 2) #euclidean distance
        return distance
    except (AttributeError, IndexError):
        return None

def recognize_gesture(hand_landmarks):
    if hand_landmarks is None:
        return "No Hand Detected", None

    distance = calculate_distance(hand_landmarks)

    if distance is None:return "No Hand Detected", None
    if distance < PINCH_THRESHOLD:return "Pinching", distance
    return "Not Pinching", distance
