
# AI Video Studio
### Transforming AI Demonstrators into Marketing Videos

## Project Overview

AI Video Studio is a free, locally running application that transforms AI demonstrator information into short marketing videos.

Users can enter product information, select a language, and automatically generate a marketing video containing visual scenes, voiceover narration, and subtitles.

This project was developed as a solo hackathon project using free tools.

## Features

- Graphical user interface built with Python and Tkinter
- English and German language selection
- Automatic voiceover generation
- Automated visual scene generation
- Video rendering using FFmpeg
- Automatic subtitle generation
- Audio and video duration synchronization
- Local processing without paid APIs or API keys

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main application |
| Tkinter | Graphical user interface |
| Pillow | Image and scene generation |
| FFmpeg | Video rendering |
| FFprobe | Audio duration detection |
| Windows System.Speech | Text-to-speech |

## How It Works

1. Enter the product name.
2. Add the product description.
3. Define the target audience.
4. Describe the business benefit.
5. Select English or German.
6. Generate the voiceover.
7. Create four visual scenes.
8. Generate subtitles.
9. Combine everything into an MP4 video.

## Installation

### Requirements

- Windows 10 or Windows 11
- Python 3
- FFmpeg and FFprobe
- Pillow

### Install Pillow

```powershell
pip install Pillow
```

### Run the application

```powershell
python app.py
```

## Project Structure

```text
AI -Hackathon 2/
├── app.py
├── video_engine.py
├── voiceover.py
├── subtitles.srt
├── README.md
└── output/
```

## Current Implementation

The application uses a local, template-based video generation pipeline.

Marketing narration is assembled from predefined text templates and user-provided product information. Visual scenes are generated using Pillow, while FFmpeg combines the video, audio, and subtitles.

Voice generation uses Windows Speech Synthesis.

The current prototype does not use a cloud-based generative AI model or paid API.

## Project Goal

To demonstrate how AI demonstrators can be transformed into accessible marketing videos through a simple, automated, and cost-free workflow.

## License

Developed as a hackathon prototype.
