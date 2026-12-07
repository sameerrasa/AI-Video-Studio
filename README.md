# AI Video Studio
### Transforming AI Demonstrators into Marketing Videos

AI Video Studio is a free, locally running desktop application that transforms technical product descriptions and AI demonstrator information into short marketing videos.

The project aims to make technical innovations easier to communicate by turning product information into a structured video presentation with visuals, narration, and subtitles.

## The Problem

Technical demonstrators and proof-of-concepts often contain valuable innovations, but explaining their benefits to customers, business stakeholders, or non-technical audiences can be challenging.

Creating professional marketing videos usually requires video editing skills, design tools, voice-over production, and additional resources.

AI Video Studio explores a simple and accessible approach to reducing this effort through a local video production workflow.

## Key Features

- **Simple Desktop Interface:** Enter product or demonstrator information through a graphical user interface.
- **Bilingual Support:** English and German interface and narration options.
- **Marketing Content:** Uses structured templates to turn product information into a marketing-oriented script.
- **Four-Scene Video Structure:** Organizes the presentation into four visual scenes.
- **Automatic Voice-over:** Generates narration using Windows built-in text-to-speech capabilities.
- **Visual Scene Generation:** Creates video scene graphics using Python and Pillow.
- **Subtitles:** Generates and integrates subtitles into the video.
- **Audio Synchronization:** Uses the actual voice-over duration to synchronize scenes and subtitles.
- **Local Processing:** Runs on the user's computer without requiring paid cloud APIs.

## How It Works

The application follows a local production pipeline:

1. **Input:** Enter the product name, description, target audience, and business benefit.
2. **Content Preparation:** Prepare marketing-oriented narration and a four-scene structure.
3. **Voice-over Generation:** Convert the narration into speech using Windows Speech Synthesis.
4. **Visual Production:** Generate scene images using Pillow.
5. **Video Rendering:** Use FFmpeg to combine visuals, narration, and subtitles.
6. **Output:** Produce a synchronized marketing video.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main application logic |
| Tkinter | Desktop graphical interface |
| Pillow | Image and scene generation |
| Windows Speech Synthesis | Text-to-speech narration |
| FFmpeg | Video and audio processing |
| FFprobe | Audio duration detection |
| Git & GitHub | Version control and project hosting |

## Requirements

- Windows 10 or Windows 11
- Python 3
- FFmpeg and FFprobe installed and accessible through PATH
- Pillow Python package

## Installation

Clone the repository:

```bash
git clone https://github.com/sameerrasa/AI-Video-Studio.git
```

Open the project directory:

```bash
cd AI-Video-Studio
```

Install the required Python package:

```bash
pip install Pillow
```

Make sure FFmpeg and FFprobe are installed and available through the system PATH.

## Run the Application

Start the desktop application:

```bash
python app.py
```

Enter your product information, select a language, and generate your marketing video.

## Project Structure

```text
AI-Video-Studio/
│
├── app.py              # Desktop application and user interface
├── video_engine.py     # Video production and synchronization
├── voiceover.py        # Text-to-speech generation
├── subtitles.srt       # Subtitle file
├── README.md           # Project documentation
└── .gitignore          # Git exclusions
```

Generated media files are stored locally in the output directory and are excluded from Git version control.

## Current Implementation and Scope

This project was developed as a solo hackathon prototype with a focus on accessibility, practical implementation, and zero-cost tools.

The current implementation uses local, template-based content preparation rather than a cloud-based large language model.

It demonstrates how several freely available technologies can be combined into an automated video production workflow.

## Current Limitations

- Marketing content is template-based and does not currently use a real generative AI model.
- Visuals are programmatically generated rather than AI-generated cinematic footage.
- Voice quality and available languages depend on installed Windows speech voices.
- The application currently focuses on a simple four-scene video format.

These limitations define the current prototype scope and provide opportunities for future development.

## Future Improvements

- Integration of optional local AI language models.
- More flexible video templates and scene layouts.
- Additional languages and voice options.
- More advanced visual storytelling.
- Custom branding, logos, and color themes.
- More export formats and video resolutions.

## Project Goal

The goal of AI Video Studio is to demonstrate how technical innovations can be transformed into accessible marketing content through a simple, automated, and cost-free local workflow.

## Demo Video

Watch AI Video Studio in action:

[▶️ Watch the AI Video Studio Demo](https://raw.githubusercontent.com/sameerrasa/AI-Video-Studio/main/demo/AI-Video-Studio-Demo.mp4)

The demo showcases the generated marketing video, including visual scenes, voice-over narration, and synchronized subtitles.
You can also find the demo file in the [`demo/`](demo/) directory.

**Built independently as a practical hackathon project.**

## Author

**Sameer Rasa**

GitHub: https://github.com/sameerrasa