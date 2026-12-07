
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"


def get_font(size, bold=False):
    path = (
        "C:/Windows/Fonts/arialbd.ttf"
        if bold else "C:/Windows/Fonts/arial.ttf"
    )

    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def create_scene(number, title, subtitle, product, filename):
    image = Image.new("RGB", (1920, 1080), "#101827")
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle(
        (90, 90, 1830, 990),
        radius=35,
        outline="#34445F",
        width=4
    )

    draw.ellipse(
        (1450, -180, 2100, 470),
        fill="#173D60"
    )

    draw.text(
        (150, 145),
        "AI VIDEO STUDIO",
        font=get_font(34, True),
        fill="#48D6C8"
    )

    draw.text(
        (150, 270),
        f"SCENE 0{number}",
        font=get_font(30, True),
        fill="#8EA4C4"
    )

    draw.text(
        (150, 380),
        title[:45],
        font=get_font(76, True),
        fill="#FFFFFF"
    )

    draw.text(
        (150, 520),
        subtitle[:90],
        font=get_font(38),
        fill="#C5D2E5"
    )

    draw.text(
        (150, 820),
        product[:55],
        font=get_font(32, True),
        fill="#48D6C8"
    )

    draw.rounded_rectangle(
        (150, 925, 1770, 945),
        radius=10,
        fill="#34445F"
    )

    progress = int(1620 * number / 4)

    draw.rounded_rectangle(
        (150, 925, 150 + progress, 945),
        radius=10,
        fill="#48D6C8"
    )

    image.save(filename)


def get_audio_duration(audio_path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(audio_path)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    return float(result.stdout.strip())


def format_timestamp(seconds):
    milliseconds = int(round(seconds * 1000))

    hours = milliseconds // 3600000
    milliseconds %= 3600000

    minutes = milliseconds // 60000
    milliseconds %= 60000

    secs = milliseconds // 1000
    milliseconds %= 1000

    return (
        f"{hours:02d}:{minutes:02d}:"
        f"{secs:02d},{milliseconds:03d}"
    )


def create_subtitles(script, segment_duration):
    subtitle_file = BASE_DIR / "subtitles.srt"

    with open(
        subtitle_file,
        "w",
        encoding="utf-8-sig"
    ) as file:

        for index, line in enumerate(script):
            start = index * segment_duration
            end = (index + 1) * segment_duration

            file.write(
                f"{index + 1}\n"
                f"{format_timestamp(start)} --> "
                f"{format_timestamp(end)}\n"
                f"{line}\n\n"
            )

    return subtitle_file


def generate_video(
    product,
    description,
    audience,
    benefit,
    voiceover_path,
    language="en"
):
    OUTPUT_DIR.mkdir(exist_ok=True)

    voiceover_path = Path(voiceover_path).resolve()

    # Determine the actual voiceover duration
    audio_duration = get_audio_duration(voiceover_path)

    # Divide the video into four equal scenes
    segment_duration = audio_duration / 4

    if language == "de":
        scenes = [
            ("DIE HERAUSFORDERUNG", description),
            ("LERNEN SIE DIE KI KENNEN", f"Entdecken Sie {product}."),
            ("MEHR GESCHÄFTSERFOLG", benefit),
            ("JETZT DURCHSTARTEN", "Treffen Sie bessere Entscheidungen mit KI.")
        ]

        script = [
            f"Suchen Sie bessere Lösungen für {audience}?",
            f"Entdecken Sie {product}.",
            f"{description} {benefit}",
            "Treffen Sie bessere Entscheidungen. Nutzen Sie die Möglichkeiten der KI."
        ]

    else:
        scenes = [
            ("THE CHALLENGE", description),
            ("MEET YOUR AI", f"Introducing {product}."),
            ("SMARTER BUSINESS", benefit),
            ("TAKE CONTROL", "Make better decisions with AI.")
        ]

        script = [
            f"Are you looking for better solutions for {audience}?",
            f"Meet {product}.",
            f"{description} {benefit}",
            "Make smarter decisions. Take control with AI."
        ]

    # Create scene images
    for index, (title, subtitle) in enumerate(scenes, start=1):
        create_scene(
            index,
            title,
            subtitle,
            product,
            OUTPUT_DIR / f"scene_{index}.png"
        )

    # Create subtitles matching the audio duration
    subtitle_file = create_subtitles(
        script,
        segment_duration
    )

    # Create FFmpeg image playlist
    playlist = OUTPUT_DIR / "scenes.txt"

    with open(playlist, "w", encoding="utf-8") as file:
        for index in range(1, 5):
            file.write(f"file 'scene_{index}.png'\n")
            file.write(f"duration {segment_duration:.3f}\n")

        file.write("file 'scene_4.png'\n")

    # Render the silent video
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", "scenes.txt",
            "-vf", "fps=30,format=yuv420p",
            "-t", str(audio_duration),
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "AI_Marketing_Video.mp4"
        ],
        cwd=OUTPUT_DIR,
        check=True
    )

    # Prepare subtitle filter
    subtitle_path = subtitle_file.resolve().as_posix()
    subtitle_path = subtitle_path.replace(":", r"\:")
    subtitle_path = subtitle_path.replace("'", r"\'")

    video_filter = (
        f"subtitles='{subtitle_path}':"
        "force_style='FontName=Arial,FontSize=22,"
        "PrimaryColour=&H00FFFFFF,"
        "OutlineColour=&H00101827,"
        "BorderStyle=1,Outline=2,Shadow=1,"
        "Alignment=2,MarginV=55'"
    )

    # Combine video, voiceover and subtitles
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", "AI_Marketing_Video.mp4",
            "-i", str(voiceover_path),
            "-vf", video_filter,
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "23",
            "-c:a", "aac",
            "-b:a", "192k",
            "-shortest",
            "-movflags", "+faststart",
            "AI_Marketing_Video_Final.mp4"
        ],
        cwd=OUTPUT_DIR,
        check=True
    )

    print(f"Audio duration: {audio_duration:.2f} seconds")
    print("Video and voiceover synchronized successfully.")

    return OUTPUT_DIR / "AI_Marketing_Video_Final.mp4"
