import os
import time
from vehicle_detection import detect_vehicles
from green_time_signal import adjust_green_signal_time

def main():
    print("Smart Adaptive Traffic Management System")
    print("=" * 40)
    
    while True:
        print("\n1. Capture and analyze traffic")
        print("2. Check current signal timing")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            # Use webcam or test image
            image_path = input("Enter image path (or 'webcam' for camera): ").strip()
            
            if image_path.lower() == "webcam":
                # Capture from webcam
                import cv2
                cap = cv2.VideoCapture(0)
                ret, frame = cap.read()
                if ret:
                    cv2.imwrite("temp_capture.jpg", frame)
                    image_path = "temp_capture.jpg"
                    print("Image captured from webcam")
                cap.release()
            
            if os.path.exists(image_path):
                vehicle_count = detect_vehicles(image_path)
                green_time = adjust_green_signal_time(vehicle_count)
                print(f"Recommended green signal time: {green_time} seconds")
            else:
                print("Image not found!")
                
        elif choice == "2":
            try:
                with open("vehicle_count.txt", "r") as f:
                    vehicle_count = int(f.read())
                green_time = adjust_green_signal_time(vehicle_count)
                print(f"Current vehicle count: {vehicle_count}")
                print(f"Current green signal time: {green_time} seconds")
            except FileNotFoundError:
                print("No vehicle count data available. Run traffic analysis first.")
                
        elif choice == "3":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()