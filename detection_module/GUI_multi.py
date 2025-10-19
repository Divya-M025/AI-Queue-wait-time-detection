import sys
import os
import cv2
import threading
from tkinter import Tk, Label, Canvas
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
root.title("Queue Wait Time Dashboard - Multi Customer")
root.geometry("1000x700")

# Canvas to display video
canvas = Canvas(root, width=900, height=500)
canvas.pack()

# Staff view label
staff_label = Label(root, text="Staff View: Full Queue", font=("Arial", 14))
staff_label.pack()
staff_info = Label(root, text="", font=("Arial", 12))
staff_info.pack()

# Customer view label
customer_label = Label(root, text="Customer View: Individual Wait Times", font=("Arial", 14))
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

        # Update staff info: show all people in queue
        queue_text = " | ".join([f"P{i+1}: {wt} min" for i, wt in enumerate(wait_times)])
        staff_info.config(text=queue_text)

        # Update customer info: show wait times for each customer
        if wait_times:
            customer_text = "\n".join([f"Customer {i+1}: {wt} min" for i, wt in enumerate(wait_times)])
            customer_info.config(text=customer_text)
        else:
            customer_info.config(text="No customers in queue")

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

# Run video loop in a separate thread
thread = threading.Thread(target=video_loop)
thread.daemon = True
thread.start()

root.mainloop()
