import sys
from rich import print
from time import sleep
import time

def printLyrics():
    # Lyrics with timing based on "Rock That Body" by Black Eyed Peas
    lines = [
        ("I wanna da-", 0.06),
        ("I wanna dance in the lights", 0.05),
        ("I wanna ro-", 0.07),
        ("I wanna rock your body", 0.08),
        ("I wanna go", 0.8),
        ("I wanna go for a ride", 1.2),
        ("Hop on the music and", 1.0),
        ("Rock your body", 1.0),
        ("Rock your body", 0.8),
        ("come on, come on", 0.6),
        ("Rock that body", 1.2),
        ("(Rock that body)", 0.8),
        ("Rock that body", 1.0),
        ("come on, come on", 0.6),
        ("Rock that body", 1.5),
    ]

    print("[bold magenta]🎵 Rock That Body - Black Eyed Peas 🎵[/bold magenta]\n")
    
    for line, delay in lines:
        for char in line:
            print(f"[bold cyan]{char}[/bold cyan]", end="", flush=True)
            sleep(0.03)
        print()
        sleep(delay)

if __name__ == "__main__":
    printLyrics()
