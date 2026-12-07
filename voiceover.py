
import subprocess
import base64
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"


def generate_voiceover(text, language="en", output_path=None):

    OUTPUT_DIR.mkdir(exist_ok=True)

    if output_path is None:
        output_path = OUTPUT_DIR / "voiceover.wav"

    output_path = Path(output_path).resolve()

    if not text.strip():
        raise ValueError("Voiceover text cannot be empty.")

    if language == "de":
        preferred_voices = [
            "Microsoft Katja",
            "Microsoft Hedda Desktop",
            "Microsoft Hedda",
            "Microsoft Stefan"
        ]
    else:
        preferred_voices = [
            "Microsoft Zira Desktop"
        ]

    voices = ",".join(preferred_voices)

    safe_path = str(output_path).replace("\\", "\\\\")

    powershell_script = f"""
Add-Type -AssemblyName System.Speech

$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer

$voices = $synth.GetInstalledVoices() |
    ForEach-Object {{ $_.VoiceInfo.Name }}

$preferred = @('{voices.replace(",", "','")}')

$selected = $null

foreach ($voice in $preferred) {{
    if ($voices -contains $voice) {{
        $selected = $voice
        break
    }}
}}

if ($selected) {{
    $synth.SelectVoice($selected)
    Write-Output "Selected voice: $selected"
}}

$synth.Rate = 0
$synth.Volume = 100

$synth.SetOutputToWaveFile("{safe_path}")

$synth.Speak(@'
{text.replace("'", "''")}
'@)

$synth.Dispose()
"""

    encoded_script = base64.b64encode(
        powershell_script.encode("utf-16le")
    ).decode("ascii")

    subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-EncodedCommand",
            encoded_script
        ],
        check=True
    )

    if not output_path.exists():
        raise RuntimeError("Voiceover file was not created.")

    print(f"Voiceover created: {output_path}")

    return output_path


if __name__ == "__main__":
    sample = "Willkommen bei AI Video Studio."
    generate_voiceover(sample, language="de")
