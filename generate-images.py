import json
from pathlib import Path

folders = [
    "images",
    "posters",
    "sponsors",
    "club-news-events",
    "header-images"
]

image_types = {".png", ".jpg", ".jpeg", ".webp"}
text_types = {".txt"}

content = {}

for folder in folders:
    path = Path(folder)

    content[folder] = {
        "images": [],
        "text": []
    }

    if path.is_dir():
        for file in sorted(path.iterdir()):
            if not file.is_file():
                continue

            extension = file.suffix.lower()

            if extension in image_types:
                content[folder]["images"].append(
                    file.as_posix()
                )

            elif extension in text_types:
                content[folder]["text"].append(
                    file.as_posix()
                )

with open("content.json", "w", encoding="utf-8") as output:
    json.dump(content, output, indent=2)
