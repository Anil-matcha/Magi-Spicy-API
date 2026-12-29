import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from magi_spicy_api import generate

print(generate("reference-to-video", {"prompt": "Keep the character from the image.", "images_list": ["https://example.com/character.jpg"], "duration": 5}))
