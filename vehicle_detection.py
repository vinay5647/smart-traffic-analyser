import cv2
import numpy as np
import os

def detect_vehicles(image_path):
    # Check if model files exist
    if not os.path.exists("yolov3.weights"):
        print("Error: yolov3.weights not found. Please download from:")
        print("https://pjreddie.com/media/files/yolov3.weights")
        return 0
    
    # Load YOLO pre-trained model for vehicle detection
    net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
    
    # Load the COCO names file (contains class names)
    classes = []
    with open("coco.names", "r") as f:
        classes = f.read().strip().split("\n")
    
    # Load the image
    if not os.path.exists(image_path):
        print(f"Error: Image {image_path} not found")
        return 0
        
    image = cv2.imread(image_path)

    # Get image dimensions
    height, width, _ = image.shape
    
    # Preprocess the image for YOLO
    blob = cv2.dnn.blobFromImage(image, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    
    # Set input blob for the network
    net.setInput(blob)
    
    # Get output layer names
    output_layers = net.getUnconnectedOutLayersNames()
    
    # Perform forward pass and get detections
    detections = net.forward(output_layers)
    
    vehicle_count = 0
    # Loop through detections
    for detection in detections:
        for obj in detection:
            scores = obj[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            
            # Vehicle classes: car(2), motorbike(3), bus(5), truck(7)
            if confidence > 0.5 and class_id in [2, 3, 5, 7]:
                vehicle_count += 1
                center_x = int(obj[0] * width)
                center_y = int(obj[1] * height)
                w = int(obj[2] * width)
                h = int(obj[3] * height)
                
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)
                
                cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(image, f"{classes[class_id]}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    # Save vehicle count to file
    with open("vehicle_count.txt", "w") as f:
        f.write(str(vehicle_count))
    
    print(f"Detected {vehicle_count} vehicles")
    
    # Display the image with detections
    cv2.imshow("Vehicle Detection", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    return vehicle_count

if __name__ == "__main__":
    image_path = input("Enter image path (or press Enter for test): ").strip()
    if not image_path:
        image_path = "test_image.jpg"
    detect_vehicles(image_path)
