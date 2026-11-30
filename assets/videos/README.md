# Videos

Portal videos are served from the GLOBALISE object store (`https://id.globalise.nl/hdl:20.500.14722/static/media/<filename>`), not from this repository.

To add a video, place it temporarily in a subfolder of this folder, upload it with `scripts/media_sync.py` and remove the local copy afterwards. See [CONTRIBUTING.md](/CONTRIBUTING.md#8-images).

Embed videos with an HTML `video` element:

```html
<video controls preload="metadata" src="https://id.globalise.nl/hdl:20.500.14722/static/media/<filename>.mp4"></video>
```

Use MP4 (H.264/AAC) with the index at the start of the file ("fast start"), so playback can begin before the whole file has loaded.
