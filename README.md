# Gen-AI Text-to-Video Generator

A simple **Flask-based web application** that generates short videos from text prompts using **Hugging Face Diffusers**.  
The app allows users to enter a prompt, generate a video using an AI model, preview it in the browser, and download the result.

---

## Features
- Generate videos from text prompts
- Preview generated videos in the browser
- Download generated videos
- Simple Flask web interface
- Runs easily on **Google Colab with GPU**

---

## 🧠 Technologies Used
- Python
- Flask
- Hugging Face Diffusers
- Transformers
- PyTorch
- ngrok (for public access in Colab)

---

▶️ How to Run on Google Colab

1️⃣ Enable GPU
1. Open Google Colab
2. Go to Runtime → Change runtime type
3. Set Hardware accelerator to GPU
4. Click Save

2️⃣ Create Project Files
1. Create a file named app.py and paste your Flask app code into it
2. Create a folder named templates
3. Inside templates, create a file named index_video.html

3️⃣ Install Dependencies
!pkill ngrok  # Kill any existing ngrok instances
!pip install -U flask diffusers transformers accelerate safetensors pyngrok torch

4️⃣ Configure ngrok
from pyngrok import ngrok
ngrok.set_auth_token("YOUR_NGROK_TOKEN")  # Replace with your ngrok token

5️⃣ Run the Application
!python app.py

6️⃣ Access the Web App
1. Colab will display a public ngrok URL
2. Open the link in your browser
3. Enter a text prompt
4. Click Generate Video
5. Wait for the video to be generated
6. Preview and download the video

⏳ Notes
1. Video generation can take several minutes, depending on GPU performance