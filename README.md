# Rock That Body - Animated Lyrics Display

A Python script that displays the lyrics to "Rock That Body" by Black Eyed Peas with a progressive letter-by-letter typing animation.

## Features

- **Letter-by-letter animation**: Each character appears individually with a small delay
- **Musical timing**: Maintains original timing between lines for synchronization with the music
- **Vibrant colors**: Uses the Rich library to display text with stylish colors
- **Clean interface**: Presents lyrics in a clear and attractive format

## Requirements

- Python 3.6+
- `rich` library

## Installation

1. Install the Rich library:
```bash
pip install rich
```

2. Run the script:
```bash
python RockThatBody_final.py
```

## Usage

Simply run the script and you'll see the lyrics to "Rock That Body" gradually appearing in your terminal with typewriter-style animation effects.

## Technologies Used

- **Python**: Main language
- **Rich**: Library for terminal text formatting
- **Time**: Timing and delay control

## Project Structure

```
├── RockThatBody_final.py    # Main script with animation
└── README.md               # This file
```

## Notes

- Delay times are calibrated to sync with the original song's rhythm
- Letter-by-letter animation uses a 0.03 second delay between characters
- Colors used are magenta for the title and cyan for the lyrics
