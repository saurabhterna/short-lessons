# Add a lesson

1. Create `lessons/<slug>/` with a web copy named `lesson.mp4`, a cover named `poster.jpg` and English captions named `captions.vtt`. Keep original recordings and editable projects outside the repository.
2. Put a matching illustration in `assets/<slug>.svg` or reuse a relevant illustration using the `art` field.
3. Copy an entry in `lessons.json`. Set a unique lowercase, hyphenated `id`, duration in seconds, topic, search terms, chapter times, references and one quick check. The first answer has index 0. Use `wide: true` for landscape video. Use `youtube` only for a verified public video ID.
4. The first entry is featured. Its optional `headline` supports trusted inline HTML and `feature` selects the hero artwork. Each lesson needs one everyday situation, three short technical points and a way to verify the result.
5. Run `python3 build.py`, then `python3 -m http.server 8000 --bind 127.0.0.1`. Open http://127.0.0.1:8000/ and check playback, captions, chapter jumps and both quiz choices on desktop and mobile.
6. Commit the content and generated pages together. Pushing to main publishes the site. Review the staged files before publishing.

Example conversions with FFmpeg

```sh
ffmpeg -i final.mp4 -map 0:v:0 -map 0:a:0 -map_metadata -1 -c:v libx264 -pix_fmt yuv420p -crf 22 -c:a aac -b:a 128k -movflags +faststart lesson.mp4
ffmpeg -i final.srt captions.vtt
```

Keep playback copies small. For a larger collection, move videos to dedicated media storage and update the video and download URLs in `build.py`. Keep captions and notes alongside the pages.
