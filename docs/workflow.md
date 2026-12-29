# Workflow

## Daily steps

1. A scheduled task suggests ideas every day at 11:13 AM UAE time (3 a day; a weekly report and 5 ideas on Sundays).
2. The channel owner picks one idea. **This is the first approval**, and the go-ahead to make the whole video.
3. The agent writes the script and makes the scenes, voiceover, music, sound effects and subtitles. It decides what suits the USA audience without asking.
4. The agent joins everything into one video, with the owner's thank-you clip at the end, and shows it with the title, description, hashtags, tags and posting time.
5. The owner approves the final video. **This is the second approval.** The agent then uploads and schedules it straight away.

Nothing is uploaded before the owner has seen and approved the final video. Budget: up to 750 vidIQ credits a video; the agent asks first if it needs more.

## House style

- Heart-touching stories about parents and family, with full emotion. Model: [She Practiced Texting You](../videos/she-practiced-texting-you/video.md). Sundays can be longer.
- 90 to 120 seconds, vertical 1080x1920.
- Story, voice and dialogue in English with an American accent, American characters and homes.
- Hindi subtitles on screen.
- The same characters through one video, new characters for each new video.
- `@SKT-HR-Studio` watermark from start to end.
- The ending carries a message, then a short thank-you clip of the owner with like, comment and subscribe. Clothes and look match the story.
- Audience: USA first, then other English-speaking countries, and the UAE.

## How a video is made

- Scenes: vidIQ `vidiq_generate_video`, one call per scene, `minimax-h3`, 768p, 9:16, 6 credits a second.
- Characters: one picture each, passed as `ingredients` so faces stay the same.
- A character's line goes in `spokenLine`. Narration is one separate voiceover over the clips.
- Text that must be readable, such as handwriting: make a still image first and use it as the start frame.
- Assembly: `build.py` in the video folder, with ffmpeg.
- Posting: a YouTube draft in vidIQ, Public, AI-content label on, 6:00 AM UAE by default.
