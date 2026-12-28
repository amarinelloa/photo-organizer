# Learning notes

## Week 3 - Day 1 (25 Dec): find photos with pathlib
- Learned: a Path is an object that knows its name, stem, suffix and parent. iterdir() goes through a folder.
- Built: find_photos returns the full Path of each .jpg photo, and photo_presentation prints them.
- Stopped: pull request #1 is merged. My photos stay private with .gitignore.
- Hard: a .venv breaks when its folder moves. Quotes inside a gh command. I left test values in my code.
- Next: Day 2, read the date and the camera from each photo (EXIF, with Pillow).

## Week 3 - Day 2 (26 Dec): read the EXIF data with Pillow
- Learned: EXIF is a hidden label in the photo. 36867 is the date taken (camera), 306 is the date of the last save (Lightroom).
- Built: photo_date and photo_camera. photo_presentation shows date, brand and model, or "unknown" when there is no data.
- Stopped: pull request #3 is merged. requirements.txt lists Pillow.
- Hard: an empty except hides my own typos. A broken file is not the same as a photo with no EXIF data.
- Next: Day 3, a Photo class that opens each photo only one time, and more about errors (raise).

## Week 3 - Day 3 (28 Dec): a Photo class and raise
- Learned: __init__ runs once for each object, so the class opens each photo only one time. raise sounds the alarm, except hears it.
- Built: class Photo with date() and camera(). find_photos raises FileNotFoundError when the folder is missing, and the main program shows one clear message.
- Stopped: pull request #5 is merged.
- Hard: a Path is only the address, it does not open the file. The check must come before the loop, not inside it.
- Next: Day 4, copy the photos into folders by date, and never overwrite a file.
