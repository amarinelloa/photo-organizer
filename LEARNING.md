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
