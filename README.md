# Smart Traffic Sign Detector
This is a computer vision project built with Python and the Roboflow API to detect traffic signs and simulate intelligent driving alerts via webcam or local video.

## Features
- Detects standard traffic signs (e.g., Speed Limits, Stop Signs, Children Crossing) in real-time.
- Supports live webcam feed or local video playback.
- Fetches inferences from cloud-based AI models.
- Triggers logical alerts based on current vehicle speed and sign context.

## How to Run
1. Install the requirements:
   `pip install opencv-python inference-sdk`
2. Get your free API key from Roboflow Universe.
3. Replace `YOUR_ROBOFLOW_API_KEY` in `main.py` with your personal key.
4. **Environment Setup:** - If your system has a webcam, the script will automatically use it.
   - If you do not have a webcam, download a short dashcam video, rename it to `test_video.mp4`, and place it in the root directory.
5. Run the script: 
   `python main.py`
6. Press `q` to exit the video window.