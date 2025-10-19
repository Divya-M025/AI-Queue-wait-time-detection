import sys
import os

# Add parent folder to Python path to access wait_time_module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from wait_time_module.wait_time_calculator import calculate_wait_times
import cv2

# List of sample videos
videos = [r"C:\Users\murug\AI_projects\Queue app\video_input\queue_sample1.mp4", "../video_input/queue_sample2.mp4"]

# Load pre-trained people detector from OpenCV
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

for video_path in videos:
    cap = cv2.VideoCapture(video_path)
    print(f"Processing video: {video_path}")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Detect people in the frame
        boxes, weights = hog.detectMultiScale(frame, winStride=(8,8))

        # Draw rectangles around detected people
        for (x, y, w, h) in boxes:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # Calculate wait times using the imported module
        people_count = len(boxes)
        wait_times = calculate_wait_times(people_count)

        # Display wait times on frame
        for i, (x, y, w, h) in enumerate(boxes):
            cv2.putText(frame, f"{wait_times[i]} min", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 2)

        # Display the frame
        cv2.imshow("Queue Detection with Wait Time", frame)
        print(f"People detected: {people_count}, Wait times: {wait_times}")

        # Press 'q' to exit early
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()

cv2.destroyAllWindows()
