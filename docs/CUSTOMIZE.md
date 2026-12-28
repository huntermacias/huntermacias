# Changing this profile

| What | Where |
| --- | --- |
| The words | `readme.md`. Everything outside the two `releases` comments is yours to edit. |
| The name at the top | `scripts/render_hero.py`. Then run `pip install fonttools brotli` and `python scripts/render_hero.py`. |
| The table of releases | `scripts/update_releases.py`, run every day by `.github/workflows/update-releases.yml`. To update it at once: Actions, "Update the releases on my profile", Run workflow. |
| The two films | `assets/spikeproof.webp` and `assets/tessalore.webp`, cut from the films on the two websites. |

`python -m unittest discover tests` checks that every picture exists, that the header still has one dot for every request, and that every moving picture has a still one.

## The header

`scripts/data/run.bin` is a copy of `public/site/run.bin` from Spikeproof: every request of the run that spikeproof.dev shows, with its start, its duration and its operation. For another run, replace the file, then change the caption in `readme.md` and the two sentences in `render_hero.py` if they no longer hold.

It plays once and stops on the name. People who asked their system for less motion get the still version. The letters are drawn as shapes, so nothing is loaded from elsewhere. Archivo is under the SIL Open Font License, in `scripts/data/Archivo-OFL.txt`.

## After a Spikeproof or Tessalore release

The table updates itself. The list under "New in 0.2.0-beta.3" and the films do not, so look at them when a version changes what they show.

## Pictures and branches

The README names its pictures by their full address on `main`. On another branch it therefore shows the pictures that are on `main`. Browsers can keep an old picture for a while, so give a picture that changed a new file name.
