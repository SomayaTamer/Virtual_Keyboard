import cv2
class VirtualKeyboard:
    def __init__(self):

        self.key_width = 52
        self.key_height = 50
        self.gap = 10

        self.layout = [ # QWERTY keyboard layout
            list("QWERTYUIOP"),
            list("ASDFGHJKL"),
            list("ZXCVBNM"),
            ["SPACE", "BACKSPACE", "ENTER"]
        ]

    def get_key_positions(self, frame_width):
        positions = []
        y = 220
        for row_index, row in enumerate(self.layout):
            x = 0
            key_widths = []

            for key in row:
                if key == "SPACE":key_widths.append(200)
                elif key == "BACKSPACE":key_widths.append(110)
                elif key == "ENTER":key_widths.append(85)
                else:key_widths.append(self.key_width)

            total_width = (sum(key_widths) + self.gap * (len(row) - 1))

            x = (frame_width - total_width) // 2

            for key, width in zip(row, key_widths):
                positions.append({
                    "key": key,
                    "x1": x,
                    "y1": y,
                    "x2": x + width,
                    "y2": y + self.key_height
                })

                x += width + self.gap
            y += self.key_height + self.gap

        return positions

    def get_hovered_key(self, cursor_x, cursor_y, frame_width): # deh 3shan to identify the key under the index fingertip

        if cursor_x is None or cursor_y is None:
            return None

        for position in self.get_key_positions(frame_width):

            if (position["x1"] <= cursor_x <= position["x2"]and position["y1"] <= cursor_y <= position["y2"]):
                return position["key"]
        return None

    def draw_rounded_rectangle(self, frame, x1, y1, x2, y2, color, radius=10):
        # Middle horizontal rectangle
        cv2.rectangle(frame,(x1 + radius, y1),(x2 - radius, y2),color,cv2.FILLED)
        # Middle vertical rectangle
        cv2.rectangle(frame,(x1, y1 + radius),(x2, y2 - radius),color,cv2.FILLED)
        # Four rounded corners
        cv2.circle(frame, (x1 + radius, y1 + radius), radius, color, cv2.FILLED)
        cv2.circle(frame, (x2 - radius, y1 + radius), radius, color, cv2.FILLED)
        cv2.circle(frame, (x1 + radius, y2 - radius), radius, color, cv2.FILLED)
        cv2.circle(frame, (x2 - radius, y2 - radius), radius, color, cv2.FILLED)


    def draw(self, frame, cursor_x=None, cursor_y=None):
        frame_height, frame_width = frame.shape[:2]
        positions = self.get_key_positions(frame_width)
        hovered_key = self.get_hovered_key(cursor_x, cursor_y, frame_width)

        for position in positions:
            key = position["key"]
            x1,y1 = position["x1"], position["y1"]
            x2,y2 = position["x2"], position["y2"]

            
            if key == hovered_key:
                color = (0, 180, 255) # Highlight the hovered key
            else:
                color = (60, 60, 60)

            self.draw_rounded_rectangle(frame, x1, y1, x2, y2,color, radius=10)
            cv2.rectangle(frame, (x1, y1), (x2, y2),(255, 255, 255), 1)

            label = key
            font_scale = 0.45 if len(label) > 1 else 0.6
            text_size = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX,
                font_scale, 1
            )[0]

            text_x = x1+(x2 - x1-text_size[0])// 2
            text_y = y1+(y2 - y1 +text_size[1])// 2

            cv2.putText(
                frame, label, (text_x, text_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                font_scale, (255, 255, 255), 1
            )
        return frame, hovered_key