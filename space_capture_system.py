import cv2
import time
from vehicle_detection import detect_vehicles
from green_time_signal import adjust_green_signal_time

def space_capture_system():
    print("CAMERA SYSTEM - PRESS SPACE TO CAPTURE")
    print("=" * 40)
    
    cap = cv2.VideoCapture(0, 700)
    time.sleep(2)
    
    if not cap.isOpened():
        print("Camera failed to open")
        return
    
    print("Camera ready!")
    print("Instructions:")
    print("1. Camera window will open")
    print("2. Click on camera window")
    print("3. Press SPACEBAR to capture")
    print("4. Press Q to quit")
    
    cycle = 1
    
    while True:
        print(f"\nCYCLE {cycle}")
        print("Camera opening... Press SPACE to capture")
        
        captured = False
        
        while not captured:
            ret, frame = cap.read()
            
            if ret:
                # Add text to frame
                cv2.putText(frame, "PRESS SPACE TO CAPTURE", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, "Press Q to quit", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                cv2.putText(frame, f"Cycle: {cycle}", (10, 110), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
                
                # Show the frame
                cv2.imshow('Traffic Camera - Press SPACE', frame)
                
                # Wait for key press
                key = cv2.waitKey(1) & 0xFF
                
                if key == 32:  # SPACE key (ASCII 32)
                    filename = f"space_capture_{cycle}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"Image captured: {filename}")
                    cv2.destroyAllWindows()
                    captured = True
                    
                elif key == ord('q') or key == 27:  # Q or ESC
                    print("System stopped")
                    cap.release()
                    cv2.destroyAllWindows()
                    return
            else:
                print("Camera read failed")
                time.sleep(0.1)
        
        # Process the captured image
        if captured:
            print("Analyzing vehicles...")
            try:
                vehicle_count = detect_vehicles(filename)
                print(f"Vehicle detection completed: {vehicle_count} vehicles")
                
                green_time = adjust_green_signal_time(vehicle_count)
                
                print("\n" + "="*50)
                print("TRAFFIC LIGHT TIMINGS")
                print("="*50)
                print(f"Vehicles detected: {vehicle_count}")
                print(f"Green light time: {green_time} seconds")
                print(f"Yellow light time: 5 seconds")
                print(f"Red light time: 60 seconds")
                print(f"Total cycle time: {green_time + 65} seconds")
                
                if vehicle_count == 0:
                    print("Traffic Status: NO TRAFFIC")
                elif vehicle_count <= 5:
                    print("Traffic Status: LIGHT TRAFFIC")
                elif vehicle_count <= 10:
                    print("Traffic Status: MEDIUM TRAFFIC")
                else:
                    print("Traffic Status: HEAVY TRAFFIC")
                print("="*50)
                
            except Exception as e:
                print(f"Error during analysis: {e}")
                print("Continuing to next cycle...")
        
        cycle += 1
        
        print("\nReady for next cycle...")
        print("Press any key to continue or wait 5 seconds...")
        
        # Wait 5 seconds or until key press
        for i in range(50):
            if cv2.waitKey(100) & 0xFF != 255:
                break
            time.sleep(0.1)
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    space_capture_system()