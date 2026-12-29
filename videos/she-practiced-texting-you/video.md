# She Practiced Texting You

90.6 seconds, 1080x1920, 24 fps.

## Build

Needs ffmpeg with libass, Python 3, Node with Playwright, and the Noto Sans, Noto Sans Devanagari and Noto Color Emoji fonts.

```sh
node shot.js          # draws end.png, the thank-you overlay
python3 build.py go   # writes final.mp4; without "go" it only prints the timeline and writes subs.ass
```

`python3 build.py sound` puts a new sound mix on the finished `final.mp4` and writes `final-new-sound.mp4`.

Two things are not in this repository and must be put back before building:

- `clips/s14.mp4`: the owner's thank-you clip, left out because it shows their face.
- `sfx/*.wav`: vidIQ library effects, left out because they are not ours to redistribute.

| File | vidIQ sound effect id |
|---|---|
| pencil.wav | foley-pencil-scribbling-on-paper-11784 |
| pen.wav | foley-ballpoint-pen-writing-11853 |
| page.wav | foley-turning-a-book-page-7070 |
| taps.wav | typewriter-phone-keypad-blips-typing-repeat-13944 |
| sent.wav | pop-message-send-bubble-0059 |
| drawer.wav | foley-wooden-drawer-opened-and-shut-14288 |
| clock.wav | foley-clock-ticking-11404 |

## Script

The Hindi subtitles are in `build.py`.

| # | Clip | Picture | Words |
|---|---|---|---|
| 1 | s01b | Notebook: "How to text my son" | Narrator: She was sixty-seven when she learned to text. She learned it for you. |
| 2 | s02 | Young Mom teaches her boy to write | Narrator: When you were little, she taught you every letter. One by one. She never got tired. |
| 3 | s03 | The boy holds up his paper | Boy: Look, Mom! I wrote your name! |
| 4 | s04r | The son leaves in the rain | Narrator: Then you grew up and moved away. And the house got quiet. |
| 5 | s05 | Mom, 67, taps a phone at night | Narrator: So every night, she practiced. Slowly. One letter at a time. |
| 6 | s06 | Mom to camera | Mom: Did you eat today, sweetheart? |
| 7 | s07 | The son, 35, in a cold office | Narrator: You were tired. So you wrote one word. Busy. |
| 8 | s08 | Mom smiles and writes in the notebook | Narrator: She smiled anyway. And wrote the rest where it wouldn't bother you. |
| 9 | s09 | Moving day, he finds the notebook | Narrator: Years later, helping her move, you found it. Page after page of messages she never sent. |
| 10 | s10 | He reads and cries | Narrator: I made your favorite soup. It snowed today. I miss you, but don't worry. |
| 11 | s11r | Mom among the boxes | Mom: I didn't want to bother you, sweetheart. |
| 12 | s12 | The son, crying | Son: I'm not busy, Mom. I'm here. |
| 13 | s13 | A long hug | Narrator: She waited for you your whole life. Don't make her wait anymore. She did everything for you. Now it's your turn. Call her today. |
| 14 | s14 | The owner smiles, hand on heart | Narrator: Thank you for watching. If this story resonates with you, please like, comment, and subscribe for more stories from the heart. |

Narrator voice: Brian (`nPczCjzI2devNBz1zQrb`). Music: `audio/music.mp3`, generated piano.

## YouTube

- **Title:** She Practiced Texting You Every Night 💔 #shorts
- **Settings:** Public, AI-content label on
- **Planned time:** 2026-12-30 06:00 UAE (2026-12-29 21:00 New York)
- **Tags:** mother's love, a mother's love, unconditional love, mother and son, heart touching story, mom and son story, emotional short film, call your mom, family story, texting mom, short film, youtube shorts

Description:

> She was 67 when she learned to text. She learned it for her son. He wrote back one word: "Busy." Years later, he found her notebook.
>
> If your mom is still waiting for your call, call her today. ❤️
>
> Who are you calling today? Tell me in the comments.
>
> Subscribe to @skt-hr-studio for more stories from the heart.
>
> #motherslove #unconditionallove #motherandson #hearttouchingstory #shorts
