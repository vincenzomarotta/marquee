# Marquee

A standalone web client for Plex Media Server. One HTML file, no build step.

![Home](screenshots/home.jpg)

| Movie page | Library |
| --- | --- |
| ![Movie page with title logo, credits and trailers](screenshots/detail.jpg) | ![Movies library with filters](screenshots/library.jpg) |

![Player with audio, subtitle, quality and speed options](screenshots/player.jpg)

| Skip intro | Skip credits | Up next |
| --- | --- | --- |
| ![Skip intro button during the opening titles](screenshots/skip-intro.jpg) | ![Skip credits button during mid-episode credits](screenshots/skip-credits.jpg) | ![Up next card at the final credits](screenshots/up-next.jpg) |

## Run it

Run the included server (Python 3, nothing to install) and open it in a browser:

```sh
python3 server.py 5174
```

Then go to `http://localhost:5174`, or `http://<this computer's address>:5174` from another device,
sign in with Plex and pick a server. To look around without a server, open `http://localhost:5174/?demo`.

`server.py` serves the app to your network and powers the phone remote. Any static web server works
too (`python3 -m http.server 5174`), just without the remote.

### On a TV

Open the address in the TV's web browser (on Samsung: the Internet app). TV browsers switch to TV mode
by themselves: arrow keys move between items, OK opens or plays, Back goes back. In the player,
OK plays and pauses (or skips the intro), left and right skip 10 seconds, up and down reach the buttons.
Choose **Sign in with a code** and enter the code at plex.tv/link on your phone.
TV mode can also be turned on from the sidebar, or with `?tv` in the address.

## What it does

- Home with Continue watching, On deck and recently added rows; the top title's trailer plays muted in the banner
- Right-click anywhere for Marquee's own menu (Shift + right-click for the browser's); press `?` for keyboard shortcuts
- Libraries with sorting, genre/decade/resolution filters, collections, paged loading, "Surprise me" (a random pick) and "Refresh library" (scan for new files)
- Movie, show, season and collection pages with title logos, IMDb / Rotten Tomatoes / TMDB scores, critic reviews,
  cast and crew pages, trailers and extras, file details (video, audio, size), and shuffle play for shows and seasons
- Playlists, a card menu (mark watched, go to show, add to playlist) and Plex Home profiles
- Player: direct play when the browser can decode the file, otherwise the server converts it; quality,
  audio and subtitle choice, browser-drawn subtitle files with timing adjustment, playback speed,
  skip intro and credits, up next across seasons and through collections, sleep timer, preview thumbnails, mini player,
  picture-in-picture, subtitle size and style, an ambient glow around the picture;
  the audio and subtitle language you pick carries over to the rest of the show
- Now playing: what's streaming from your server
- Remote: on a phone, open Remote in the sidebar to control Marquee on a TV or computer, or choose
  "Play on ..." on any movie or episode (needs `server.py`)
- Screensaver: artwork from your libraries after 5 idle minutes, when nothing is playing
- Year in review: hours watched, top shows, movies, genres and busiest months and days, per profile
- Home screen and app window: browsers only offer to install a site served over HTTPS or opened on the
  same machine (`localhost`). At a plain `http://<address>:5174`, add it to the home screen instead:
  Android Chrome: ⋮ menu → "Add to Home screen"; iPhone Safari: Share → "Add to Home Screen";
  desktop Chrome: ⋮ menu → "Cast, save and share" → "Install page as app"

## Notes

- Your Plex sign-in is kept in the browser's local storage only.
- Preview thumbnails need "Generate video preview thumbnails" turned on in the Plex server settings.
- Subtitles embedded in a video file are burned into the picture by the server; only separate
  subtitle files (.srt, .vtt) can be drawn by the browser and re-timed.
