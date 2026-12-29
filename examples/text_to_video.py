import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from magi_spicy_api import generate

print(generate("text-to-video", {"prompt": "A dancer on a neon-lit rooftop at night.", "resolution": "720p", "duration": 5}))
