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

Serve the folder over `localhost` (or HTTPS) and open it in a browser:

```sh
python -m http.server 5174
```

Then go to `http://localhost:5174`, sign in with Plex and pick a server.
To look around without a server, open `http://localhost:5174/?demo`.

## What it does

- Home with Continue watching, On deck and recently added rows
- Libraries with sorting, genre/decade/resolution filters, collections, paged loading and "Surprise me" (a random pick)
- Movie, show, season and collection pages with title logos, IMDb / Rotten Tomatoes / TMDB scores, critic reviews,
  cast and crew pages, trailers and extras, file details (video, audio, size), and shuffle play for shows and seasons
- Playlists, a card menu (mark watched, go to show, add to playlist) and Plex Home profiles
- Player: direct play when the browser can decode the file, otherwise the server converts it; quality,
  audio and subtitle choice, browser-drawn subtitle files with timing adjustment, playback speed,
  skip intro and credits, up next across seasons, sleep timer, preview thumbnails, mini player;
  the audio and subtitle language you pick carries over to the rest of the show
- Now playing: what's streaming from your server
- Year in review: hours watched, top shows, movies, genres and busiest months and days, per profile
- Installable as an app (Chrome: "Install Marquee" in the address bar)

## Notes

- Your Plex sign-in is kept in the browser's local storage only.
- Preview thumbnails need "Generate video preview thumbnails" turned on in the Plex server settings.
- Subtitles embedded in a video file are burned into the picture by the server; only separate
  subtitle files (.srt, .vtt) can be drawn by the browser and re-timed.
