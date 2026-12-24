
import cv2
import av
import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase

from model.preprocess import preprocess_frame
from model.hand_tracking import HandTracker
from model.predict import recognize_gesture
from model.keyboard import VirtualKeyboard
import threading


# Page Configuration
st.set_page_config(page_title="Virtual Keyboard",page_icon="⌨️",layout="wide")

#load css
def load_css(file_path):
    with open(file_path, encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>",unsafe_allow_html=True)
load_css("css/style.css")

st.markdown("""
<div>
    <h1 class="app-title">Virtual Keyboard</h1>
    <p class="app-subtitle">
        Type using hand gestures and real-time computer vision
    </p>
</div>
""", unsafe_allow_html=True)

# Webcam Processor
class SharedState:
    def __init__(self):
        self.typed_text = ""
        self.lock = threading.Lock()
        
class KeyboardVideoProcessor(VideoProcessorBase):

    def __init__(self, shared_state):
        self.tracker = HandTracker()
        self.keyboard = VirtualKeyboard()
        self.shared_state = shared_state
        self.typed_text = ""
        self.was_pinching = False

    def recv(self, frame):

        # Read and mirror webcam frame
        frame_bgr = frame.to_ndarray(format="bgr24")
        frame_bgr = cv2.flip(frame_bgr, 1)
        frame_rgb = preprocess_frame(frame_bgr)

        results = self.tracker.detect_hands(frame_rgb)

        display_frame = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)
        hand_landmarks = self.tracker.get_hand_landmarks(results)

        cursor_x = None
        cursor_y = None

        if hand_landmarks is not None:
            self.tracker.draw_landmarks(display_frame, results)
            index_tip = hand_landmarks.landmark[8]
            thumb_tip = hand_landmarks.landmark[4]
            
            frame_height, frame_width = display_frame.shape[:2]

            index_x = int(index_tip.x * frame_width)
            index_y = int(index_tip.y * frame_height)

            thumb_x = int(thumb_tip.x * frame_width)
            thumb_y = int(thumb_tip.y * frame_height)
            
            cv2.circle(display_frame,(index_x, index_y),10,(0, 255, 255),cv2.FILLED)
            cv2.circle(display_frame,(thumb_x, thumb_y),10,(255, 150, 0),cv2.FILLED)

            cursor_x = index_x
            cursor_y = index_y

        display_frame, hovered_key = self.keyboard.draw(display_frame, cursor_x, cursor_y)

        # Recognize gesture
        gesture, distance = recognize_gesture(hand_landmarks)
        is_pinching = gesture == "Pinching"

        if is_pinching and not self.was_pinching:

            if hovered_key == "SPACE":
                self.typed_text += " "

            elif hovered_key in ["BACKSPACE", "DELETE"]:
                self.typed_text = self.typed_text[:-1]

            elif hovered_key == "ENTER":
                self.typed_text += "\n"

            elif hovered_key is not None:
                self.typed_text += hovered_key

        self.was_pinching = is_pinching
        with self.shared_state.lock:
             self.shared_state.typed_text = self.typed_text

        # Display debugging information
        distance_text = (f"{distance:.3f}" if distance is not None else "N/A")

        cv2.putText(
            display_frame,
            f"Gesture: {gesture}",
            (10, 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 0),
            2
        )
        cv2.putText(
            display_frame,
            f"Distance: {distance_text}",
            (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 0),
            2
        )
        cv2.putText(
            display_frame,
            f"Hovered: {hovered_key or 'None'}",
            (10, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 0),
            2
        )
        # Display typed text
        cv2.putText(
            display_frame,
            "Typed: " + self.typed_text[-30:].replace("\n", " | "),
            (10, 105),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            2
        )
        return av.VideoFrame.from_ndarray(display_frame,format="bgr24")

@st.fragment(run_every="500ms")
def display_typed_text(shared_state):

    with shared_state.lock:
        final_text = shared_state.typed_text

    st.subheader("Your Typed Text")

    st.text_area(
        "Text entered using the virtual keyboard:",
        value=final_text,
        height=150,
        disabled=True
    )


# Webcam Display
if "shared_state" not in st.session_state:
    st.session_state.shared_state = SharedState()

shared_state = st.session_state.shared_state
left, center, right = st.columns([1, 3, 1])

with center:
    webrtc_streamer(
        key="virtual-keyboard",
        video_processor_factory=lambda: KeyboardVideoProcessor(shared_state),
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True
    )

    display_typed_text(shared_state)