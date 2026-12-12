"""Combine narration + visuals into an mp4 (Week 4)."""
from pathlib import Path


def make_narration(text: str, out="outputs/videos/narration.wav") -> str:
    import pyttsx3
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    engine = pyttsx3.init()
    engine.save_to_file(text, out)
    engine.runAndWait()
    return out


def build_video(image_path: str, audio_path: str, out="outputs/videos/tactical_summary.mp4") -> str:
    from moviepy.editor import AudioFileClip, ImageClip
    audio = AudioFileClip(audio_path)
    clip = ImageClip(image_path).set_duration(audio.duration).set_audio(audio)
    clip.write_videofile(out, fps=24)
    return out
