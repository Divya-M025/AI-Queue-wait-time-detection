import sys
import os
import cv2
import threading
from tkinter import Tk, Label, Button, Canvas, PhotoImage
from PIL import Image, ImageTk

# Add parent folder to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from wait_time_module.wait_time_calculator import calculate_wait_times

# Video path
video_path = "../video_input/queue_sample1.mp4"

# Initialize OpenCV HOG people detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# GUI Window
root = Tk()
root.title("Queue Wait Time Dashboard")
root.geometry("900x600")

# Canvas to display video frames
canvas = Canvas(root, width=800, height=450)
canvas.pack()

# Labels for staff and customer info
staff_label = Label(root, text="Staff View: Queue Status", font=("Arial", 14))
staff_label.pack()
staff_info = Label(root, text="", font=("Arial", 12))
staff_info.pack()

customer_label = Label(root, text="Customer View: Your Wait Time", font=("Arial", 14))
customer_label.pack()
customer_info = Label(root, text="", font=("Arial", 12))
customer_info.pack()

# Function to update video frames
def video_loop():
    cap = cv2.VideoCapture(video_path)
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        boxes, _ = hog.detectMultiScale(frame, winStride=(8,8))
        people_count = len(boxes)
        wait_times = calculate_wait_times(people_count)

        # Draw rectangles and wait times on frame
        for i, (x, y, w, h) in enumerate(boxes):
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, f"{wait_times[i]} min", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 2)

        # Update staff info (full queue)
        queue_text = " | ".join([f"P{i+1}: {wt} min" for i, wt in enumerate(wait_times)])
        staff_info.config(text=queue_text)

        # Update customer info (first person in queue)
        if wait_times:
            customer_info.config(text=f"Your estimated wait time: {wait_times[0]} min")
        else:
            customer_info.config(text="No one in queue")

        # Convert frame to PhotoImage
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        imgtk = ImageTk.PhotoImage(image=img)

        canvas.create_image(0, 0, anchor="nw", image=imgtk)
        canvas.image = imgtk

        # Short delay
        if cv2.waitKey(20) & 0xFF == ord('q'):
            break

    cap.release()

# Start video loop in a thread
thread = threading.Thread(target=video_loop)
thread.daemon = True
thread.start()

root.mainloop()
