# betteropenrocket

OpenRocket 24.12 in the browser (CheerpJ) + flight path / landing dispersion on satellite imagery.

```
Rocket web - OpenRocket in the browser + flight path / landing on satellite imagery

Run (Linux/macOS/Windows, needs Python 3):
    python3 serve.py
then open http://localhost:8080 in Chrome or Firefox.
First run downloads OpenRocket-24.12.jar (~83 MB) into this folder.

1. Start OpenRocket -> full OpenRocket 24.12 GUI (via CheerpJ, Java 17). Save to /files/<name>.ork.
2. Load that file (type its path, click Load) or pick any .ork from disk. Pick a sim, set/click the launch site.
3. Landing dispersion: GFS ensemble forecast wind (Open-Meteo) or manual wind -> 50/95/99% ellipses.

Internet needed for: CheerpJ runtime, Esri satellite tiles, Open-Meteo forecast.
CheerpJ is free for personal / non-commercial use; check cheerpj.com/licensing before any business use.
Plain "python -m http.server" will NOT work for OpenRocket: CheerpJ needs HTTP Range requests, which serve.py adds.

Hosting on Vercel: import this repo at vercel.com/new (framework preset "Other").
vercel.json + build.sh download the jar at build time, so it never goes in git.
```

## GitHub Pages
Settings → Pages → Source: **GitHub Actions**. Every push to `main` builds and deploys to
https://ved-patel226.github.io/betteropenrocket/
