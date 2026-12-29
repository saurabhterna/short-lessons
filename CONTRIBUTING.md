# Add a YouTube lesson

1. Verify that the video is public on the channel and copy its 11-character YouTube ID. Keep video files and recordings outside this repository.
2. Create `lessons/<slug>/` with a cover named `poster.jpg` and captions named `captions.vtt`, in the language of the video. Add the card illustration in `assets/<slug>.svg` or reuse an illustration with the `art` field.
3. Copy an entry in `lessons.json`. Set a unique `id`, the verified `youtube` ID, duration and chapter times in seconds. Use one everyday example, three short technical steps, a quick check and official references. The first answer has index 0.
4. Put the lesson in its group. English lessons need `groups`, with one or more of `ai`, `oci` and `security`. The first one is its shelf on the home page. Marathi lessons need `"lang": "mr"` and Hindi lessons `"lang": "hi"`, and they join their own group. Names, order and texts of the groups are at the top of `build.py`.
5. The first entry is featured. Its optional `headline` supports trusted inline HTML and `feature` selects the hero artwork.
6. Run `python3 build.py` and preview with `python3 -m http.server 8000 --bind 127.0.0.1`. Check the watch link, YouTube chapter times, captions and quiz in the browser at http://127.0.0.1:8000/.
7. Review the staged files and commit the generated pages along with the content. Pushing to main publishes the site.

To convert captions, run `ffmpeg -i final.srt captions.vtt` in the source folder and copy just the captions into the lesson folder.
