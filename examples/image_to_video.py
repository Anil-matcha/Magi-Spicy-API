import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from magi_spicy_api import generate

print(generate("image-to-video", {"image_url": "https://example.com/first-frame.jpg", "prompt": "Slow push in.", "duration": 5}))
