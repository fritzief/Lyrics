import time
from rich.console import Console

console = Console()


def animate_text(text: str, speed: float, style: str):
    for ch in text:
        console.print(ch, end="", style=style)
        time.sleep(speed)
    console.print()


def sing_song():
    lyrics = [
        ("You are my sun in my skies", 0.0, 0.09),
        ("You are the days in my nights, baby", 3.5, 0.09),
        ("You're everything I wanted", 7.2, 0.09),
        ("You are the reason I smile", 10.8, 0.08),
        ("You put the worth in my while, baby", 14.1, 0.08),
        ("You're everything I wanted", 18.0, 0.09),
        ("Never in my life have I been more sure", 21.2, 0.08),
        ("You're everything I wanted", 26.0, 0.1),
    ]

    start_time = time.time()
    for lyric, delay, speed in lyrics:
        target_time = start_time + delay
        now = time.time()
        if now < target_time:
            time.sleep(target_time - now)
        animate_text(lyric, speed, style="bold yellow on blue")


if __name__ == "__main__":
    sing_song()
