MOTION GRAPHICS ASSETS (motionai)

BG contains 4 smooth SaaS-grade portrait background images (Background_Image_1.jpg to Background_Image_4.jpg) documented in BG/BG-CATALOG.md. Every no-voiceover motion graphics video must use a background from BG/ (scaled/rotated/cropped cleanly with ffmpeg, never stretched).

The logo/ folder has been intentionally removed. Whenever a video needs a logo or real image, fetch a clear, non-watermarked asset from the internet, remove its background and unnecessary objects using scripts/filter_image.py, save it cleanly inside your project assets/clean/ folder, log sources in assets-sources.md, and animate it with premium SaaS staging.

SFX/ contains the fully organized, deduplicated real sound effects library indexed in SFX/SFX-CATALOG.json and SFX/SFX-INDEX.md. Mix real local audio files via ffmpeg (scripts/mix_sfx_ffmpeg.py) instead of synthesized primary SFX.
