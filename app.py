from flask import Flask, render_template, request, send_file
from diffusers.utils import export_to_video
from diffusers import DiffusionPipeline
import torch
import os

app = Flask(__name__)

device = "cuda" if torch.cuda.is_available() else "cpu"

print(f"Loading Text-to-Video model on {device}...")

pipe = DiffusionPipeline.from_pretrained(
    "damo-vilab/text-to-video-ms-1.7b",
    torch_dtype=torch.float16 if device == "cuda" else torch.float32,
    variant="fp16"
)

pipe = pipe.to(device)

# Memory optimizations (important for Colab)
pipe.enable_model_cpu_offload()
pipe.unet.enable_forward_chunking(chunk_size=1, dim=1)
pipe.vae.enable_slicing()

print("Model loaded!")

VIDEO_FOLDER = "generated_videos"
os.makedirs(VIDEO_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    video_file_name = None
    prompt = None

    if request.method == "POST":
        prompt = request.form.get("prompt")
        if prompt:
            print(f"Generating video for prompt: {prompt}")

            result = pipe(
              prompt,
              num_frames=32,
              num_inference_steps=50,  
              guidance_scale=9.0,  
              negative_prompt="watermark, text, logo, words, letters")
            video_frames = result.frames[0]

            video_file_name = "generated_video.mp4"
            video_path = os.path.join(VIDEO_FOLDER, video_file_name)

            export_to_video(video_frames, video_path, fps=8)

    return render_template(
        "index_video.html",
        video_file_name=video_file_name,
        prompt=prompt
    )


# Route to serve video to browser
@app.route("/videos/<filename>")
def serve_video(filename):
    return send_file(os.path.join(VIDEO_FOLDER, filename))


# Route to download video
@app.route("/download/<filename>")
def download(filename):
    path = os.path.join(VIDEO_FOLDER, filename)
    if os.path.exists(path):
        return send_file(path, as_attachment=True)
    return "File not found.", 404


if __name__ == "__main__":
    from pyngrok import ngrok
    public_url = ngrok.connect(5000)
    print(f"Public URL: {public_url}")
    app.run(port=5000)