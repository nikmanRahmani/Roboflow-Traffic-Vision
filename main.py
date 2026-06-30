import cv2
from inference_sdk import InferenceHTTPClient

CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="YOUR_ROBOFLOW_API_KEY"
)
MODEL_ID = "gtsrb-traffic-sign-detection-ams4p/1"
CURRENT_SPEED = 60  

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam not found. Switching to local video (test_video.mp4)...")
    cap = cv2.VideoCapture("test_video.mp4")

if not cap.isOpened():
    print("Error: Neither webcam nor video file found. Exiting...")
    exit()

def trigger_alert(class_name, speed):
    class_name = class_name.lower()
    
    if "speed limit 30" in class_name or "30km" in class_name:
        if speed > 30:
            return f"⚠️ Warning! Speed Limit 30 - Your speed ({speed}) is too high."
        return "✅ Speed Limit 30 - Speed is optimal."
        
    elif "speed limit 50" in class_name or "50km" in class_name:
        if speed > 50:
            return f"⚠️ Warning! Speed Limit 50 - Your speed ({speed}) is too high."
        return "✅ Speed Limit 50 - Speed is optimal."
        
    elif "children" in class_name or "pedestrian" in class_name or "school" in class_name:
        if speed > 30:
            return f"🚨 Critical: School Zone! Speed ({speed}) is high. Brake now!"
        return "⚠️ Caution: School Zone nearby."
        
    elif "stop" in class_name:
        return "🛑 Alert: Stop Sign! Full stop required."
        
    return f"ℹ️ Detected: {class_name}"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    try:
        result = CLIENT.infer(frame, model_id=MODEL_ID)
        predictions = result.get('predictions', [])
        
        for pred in predictions:
            confidence = pred['confidence']
            if confidence < 0.5:
                continue

            x, y, w, h = int(pred['x']), int(pred['y']), int(pred['width']), int(pred['height'])
            class_name = pred['class']
            
            x1, y1 = int(x - w / 2), int(y - h / 2)
            x2, y2 = int(x + w / 2), int(y + h / 2)

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{class_name} ({confidence:.2f})", (x1, y1 - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            alert = trigger_alert(class_name, CURRENT_SPEED)
            print(alert)
            
    except Exception:
        pass

    cv2.imshow('Smart Traffic Vision', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()