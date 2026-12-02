# Step 1 of the ad maker: turn text into a spoken MP3 with edge-tts.
# edge-tts uses Microsoft Edge's free online voices (no API key needed, but you need internet).
import asyncio
from pathlib import Path

import edge_tts

VOICE = "en-US-AriaNeural"  # list all voices with:  python -m edge_tts --list-voices
TEXT = "Tired of cold coffee? Meet the Warm Mug. It keeps your drink hot for hours."

OUT_DIR = Path("output")


async def narrate(text, out_file, voice=VOICE):
    """Save `text` as speech in `out_file` (an .mp3)."""
    tts = edge_tts.Communicate(text, voice, rate="+5%")  # rate: speak a little faster
    await tts.save(str(out_file))


if __name__ == "__main__":
    OUT_DIR.mkdir(exist_ok=True)
    out_file = OUT_DIR / "narration.mp3"
    asyncio.run(narrate(TEXT, out_file))  # edge-tts is "async", so we run it with asyncio
    print(f"Saved {out_file}")
