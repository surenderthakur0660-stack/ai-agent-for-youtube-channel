# Grandpa's Map Had One Road Missing

91 seconds, 1080x1920, 24 fps. Grandparents & Family.

## Build

Needs the same tools as [She Practiced Texting You](../she-practiced-texting-you/video.md), and the Caveat font (SIL Open Font License, `map/caveat.woff2`) installed for the titles.

```sh
node map/map.js && python3 map/map.py   # draws the finished map, clips/s15.mp4
node shot.js                            # draws end.png, the thank-you overlay
python3 build.py go                     # writes final.mp4
```

Not in this repository, and must be put back before building:

- `clips/owner.mp4`: the owner's thank-you clip, left out because it shows their face.
- `unused/s06-no-belt.mp4`: only its sound is used, for the two lines in the truck. The picture showed the girl without a seat belt, so it must never be shown.
- `sfx/*.wav`: vidIQ library effects, left out because they are not ours to redistribute.

| File | vidIQ sound effect id |
|---|---|
| pencil.wav | foley-pencil-scribbling-on-paper-11784 |
| steps.wav | foley-footsteps-on-gravel-11432 |
| birds.wav | nature-morning-birds-in-a-forest-7041 |
| bell.wav | ding-bicycle-bell-ring-7012 |
| truck.wav | foley-truck-engine-11426 |

`s05a` is `s05` slowed 1.25 times. The 1974 scene uses his side of `s09-walter` and her side of `s09-june`: in each take one of the two looked too old.

## Script

No narrator: the characters speak on camera in the clips' own voices. The Hindi subtitles are in `build.py`. Places: a farmhouse kitchen, a country road, an old oak lane (today and in 1974).

| # | Clip | Picture | Words |
|---|---|---|---|
| 1 | s01 | A finger follows a road on a hand-drawn map and stops at a gap. Large text: One road is missing | Abby: Grandpa, you forgot a road. |
| 2 | s02 | Walter takes off his glasses | Walter: I drew every road in this county. I didn't forget. |
| 3 | s03 | Abby frowns over the map | Abby: Then why is it empty? |
| 4 | s04 | He holds out a pencil. June is already putting on her coat | Walter: Fifty years, and nobody ever asked. Get your coat. |
| 5 | s05a | The green pickup, and a red barn ahead on the left | Abby: Left at the red barn? Walter: Left at the red barn. |
| 6 | s07 | Abby looks round the empty lane | Abby: It's just an old dirt road. |
| 7 | s08 | They walk down the lane | Walter: I was twenty-two. A mapmaker. And completely lost. |
| 8 | s09a | Close on Walter | Walter: A girl on a bicycle gave me directions. |
| 9 | s09b, c, d | 1974: he is lost, she points the way, he forgets the map | |
| 10 | s10 | He bends down to Abby | Walter: I saved this road for someone who'd ask. |
| 11 | s11 | Abby draws the missing road | |
| 12 | s12 | By the fence | Abby: Were her directions good? Walter: Terrible. I came back three times. |
| 13 | s13 | June has walked up | June: I knew the way, Walter. I wanted you to come back. |
| 14 | s14 | They laugh and hug; Abby turns to the camera | Abby: Ask your grandparents one question today. |
| 15 | s15 | "Grandma's Road" is written on the map | Abby: They saved you the answer. |
| 16 | owner | The owner by a wooden fence at sunset, with a wave | Voice: Thank you for riding along. Like, comment, and subscribe. |

Closing voice: Chris (`iP95p4xoKVk53GoZ742B`). Music: a new clarinet and strings waltz made for this video.

## YouTube

- **Title:** Grandpa's Map Had One Road Missing #shorts
- **Settings:** Public, not made for kids, AI-content label on
- **Planned:** 2027-01-04 05:00 UAE (2027-01-03 20:00 New York), after the owner's yes
- **Credits used:** 741
- **Tags:** grandparents, grandpa and granddaughter, grandparents love story, how we met, family story, heartwarming story, wholesome story, old map, love story, emotional short film, short film, youtube shorts

Description:

> Grandpa drew every road in the county. All but one. For fifty years, nobody asked why.
>
> Then his granddaughter did. And Grandma had a secret of her own.
>
> What question would you ask your grandparents today? Tell me in the comments.
>
> An original family story by @skt-hr-studio. A new one every day.
>
> #grandparents #familystory #lovestory #heartwarming #shorts
