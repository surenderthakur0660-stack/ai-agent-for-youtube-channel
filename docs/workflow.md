# Workflow

## Daily steps

1. A scheduled task suggests ideas every day at 11:13 AM UAE time (3 a day; a weekly report and 5 ideas on Sundays).
2. The channel owner picks one idea. **This is the first approval**, and the go-ahead to make the whole video.
3. The agent writes the script and makes the scenes, voiceover, music, sound effects and subtitles. It decides what suits the USA audience without asking.
4. The agent joins everything into one video, with the owner's thank-you clip at the end, and shows it with the title, description, hashtags, tags and posting time.
5. The owner approves the final video. **This is the second approval.** The agent then uploads and schedules it straight away.
6. After every upload, the agent tells the owner how many credits the video used, how many are left, and about how many more videos that covers.

Budget: up to 750 vidIQ credits a video; the agent asks first if it needs more. The owner adds credits when they run low.

Save credits, but never at the cost of quality:

- Write exact scene prompts so few scenes need remaking, and remake only the scene that is wrong.
- Give each clip only the seconds the story needs.
- Do the joining, subtitles, watermark, sound mix and 1080p finish with ffmpeg, which is free.
- Use vidIQ's free sound effect library before making new sounds.

### If the owner doesn't reply

- **Ideas:** after 6 hours, the agent picks the most emotional idea that also suits the owner's closing clip, and makes it.
- **Final video:** it is always shown in the chat first. After 6 hours with no reply at all, the agent schedules that exact video for the next 6:00 AM UAE slot.
- Any reply about the video, such as a change, a question or "wait", stops this. The agent then needs a clear yes.
- Nothing goes out on silence if a check failed or YouTube asks the owner to verify.

## House style

- Heart-touching stories about parents and family, with full emotion. Model: [She Practiced Texting You](../videos/she-practiced-texting-you/video.md).
- 90 to 120 seconds, never longer, vertical 1080x1920.
- Story, voice and dialogue in English with an American accent, American characters and homes.
- Hindi subtitles on screen.
- The same characters through one video, new characters for each new video.
- `@SKT-HR-Studio` watermark from start to end.
- The ending carries a message, then a short thank-you clip of the owner with like, comment and subscribe. Clothes and look match the story.
- Audience: USA first, then other English-speaking countries, and the UAE.

## Opening and title

- The most painful line comes in the first 2 seconds, spoken and in large English text on screen. No logo, greeting or slow build-up.
- Sound-off test: after 3 seconds without sound, a viewer can tell who hurts and why. If not, redo the opening.
- Title: one specific question the viewer answers in their head, such as "Did You Know Theirs?". This is a test: the best Short used one, but the second and third best did not.
- At most one Short a day. Stay with parents, regret and love.

## Continuity and quality rules

The video must feel like one real film crew shot it, in order, in one place.

**Before making any clip**

- One story with one punchline. Every scene leads to it, step by step; cut any scene that doesn't.
- At most 3 places. The family home is the same house in every scene, childhood included.
- Write a continuity sheet: for each scene the place, time of day, weather, light, clothes, props, where each person stands, and what they are doing when the scene begins and ends.
- Make one picture of each place and use it with the character pictures in every scene set there, so walls, windows and furniture match.
- When action carries on, start the next clip from the last frame of the one before. If someone walks somewhere, show the way in order.
- When time or place changes, make it clear with one simple, soft transition.
- Time every line first. Only one voice at a time, with a pause of at least 0.4 seconds between voices. The narrator never talks over a character or repeats a line.
- Words, picture, place and sound in a scene must match.

**Sound levels**

- Voices and dialogue are the loudest thing and stay clear.
- Small sounds (pen, pencil, footsteps, pages, typing, clock, phone buzz, crying breaths) are light: clearly there, never sharp or annoying. Not too low, not too high.
- Keep their peaks about 20 dB or more under the voice peaks, soften the scratchy high part, and don't let one run on and on. A phone buzz or a sob may be a little higher, for a moment.
- Measure them against the voice before showing the video.

**After making the clips**

- Look at every clip next to the ones before and after it: same faces, clothes, room, light and props; natural movement; correct hands and readable text.
- Remake a clip that breaks the story. Don't hide it with a cut.

**Before showing the final video**

- Check the timeline for overlapping voices or subtitles, and check the spoken words.
- Check for freezes, black frames, jumps, sudden loudness changes and wrong subtitles.
- Render once at a time, then play the finished file through to be sure it isn't damaged.
- Show it only when every check passes. If something can't be fixed, say so plainly.

## How a video is made

- Scenes: vidIQ `vidiq_generate_video`, one call per scene, `minimax-h3`, 768p, 9:16, 6 credits a second.
- Characters: one picture each, passed as `ingredients` so faces stay the same.
- A character's line goes in `spokenLine`. Narration is one separate voiceover over the clips.
- Text that must be readable, such as handwriting: make a still image first and use it as the start frame.
- Assembly: `build.py` in the video folder, with ffmpeg.
- Posting: a YouTube draft in vidIQ, Public, AI-content label on, 6:00 AM UAE by default.
