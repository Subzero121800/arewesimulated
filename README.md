<div align="center">

<img src="docs/social-card.png" alt="Are We Simulated? A simulated universe on a dark scope with four physics detectors." width="760">

# Are We Simulated?

**Build a universe. Try to catch it being fake.**

An interactive test bench that runs, inside a tiny universe, four experiments physicists have proposed for our own reality, then lets you weigh the Drake Equation, the Fermi Paradox and Bostrom's simulation argument to set your own odds.

[![Live site](https://img.shields.io/badge/live-arewesimulated.com-ff4f00?style=flat-square)](https://arewesimulated.com)
[![License: MIT](https://img.shields.io/badge/license-MIT-2e3135?style=flat-square)](LICENSE)
[![No build step](https://img.shields.io/badge/build-none-2e3135?style=flat-square)](#run-it-locally)
[![No tracking](https://img.shields.io/badge/tracking-none-2e3135?style=flat-square)](https://arewesimulated.com/disclaimer/)

[**Open the test bench →**](https://arewesimulated.com) &nbsp;·&nbsp; [Guide &amp; FAQ](https://arewesimulated.com/guide/) &nbsp;·&nbsp; [Disclaimer &amp; privacy](https://arewesimulated.com/disclaimer/)

</div>

---

<img src="docs/screenshot.png" alt="The test bench: a dark scope with particles, clocks and the observer's spotlight, the host's settings panel, and the four detectors below." width="100%">

## The idea

If our universe were a simulation running on finite hardware, its host might cut corners: compute space on a grid, round numbers, skip work nobody is watching, drop collisions in crowded places. Each shortcut would break a law of physics in a way the inhabitants could, in principle, measure.

This site builds a small universe in your browser and lets you be the host. Turn on a shortcut and watch the universe's own scientists catch it. Then switch to **Perfect emulation**: every detector goes silent. Switch to **Base reality**: the same silence, because the code is identical.

> A detector can only ever find a shortcut. **Silence proves nothing.**

Every real version of these tests run on our universe has come back null so far.

## What's inside

| | |
|---|---|
| **The bench** | A live particle universe with clocks and a movable observer. Be the host and choose how it is computed, or play a **mystery round** where the settings are hidden and you guess. |
| **Four detectors** | Each one copies a published idea, and explains its reading in plain language. |
| **The verdict** | Your starting belief, moved by the evidence, on one scale from base reality to simulated. The two evidence weights are labelled model assumptions and are adjustable. |
| **Drake Equation** | **Simple** (three plain questions) or **Detailed** (all seven terms, with presets), with a galaxy of predicted civilizations. |
| **Fermi Paradox** | The classic answers, including the simulation answer, and an option to count the Great Silence as weak evidence. |
| **Bostrom's argument** | Turn three fractions into the odds that a mind like ours is simulated, and use that as your prior. |
| **Our universe** | The same tests run for real, with links to the papers. |

### Every page

| Page | What you do there |
|---|---|
| [Test bench](https://arewesimulated.com/) (`/`) | The bench, the four detectors, the verdict, Drake, Fermi, Bostrom and the real-universe record, on one page. |
| [Gravity](https://arewesimulated.com/gravity/) | Lift a paperclip with a magnet, compare the four forces on a log scale, and see how finely the Higgs mass is tuned. |
| [Light speed](https://arewesimulated.com/light-speed/) | Run a light clock at any speed and test whether the speed of light looks like a host's update rate. |
| [Holographic limit](https://arewesimulated.com/holographic-limit/) | Compare a hard drive, a brain, a black hole and the universe against the most bits their surface can hold. |
| [Compute budget](https://arewesimulated.com/compute-budget/) | Pick a host computer and see whether physics lets it run the whole universe, or only the minds in it. |
| [Error codes](https://arewesimulated.com/error-codes/) | Break and repair a real error-correcting code, then read what the "code in physics" papers actually claim. |
| [Fibonacci](https://arewesimulated.com/fibonacci/) | Grow a sunflower seed by seed, move off the golden angle, and sort the true Fibonacci claims from the myths. |
| [Glitch reports](https://arewesimulated.com/glitches/) | Take a one-minute false-memory test, work out real coincidence odds, and see Mandela-effect reports scored against research. |
| [Bench Shift](https://arewesimulated.com/game/) (`/game/`) | A ten-station browser game that runs the site's tests as lab stations and scores your evidence ledger. |
| [Guide & FAQ](https://arewesimulated.com/guide/) | How to use the bench and what each detector and number means. |
| [Disclaimer & privacy](https://arewesimulated.com/disclaimer/) | What the odds mean, how sources are summarised, and what the site does with your data (nothing). |

### The four detectors

| Detector | What a cheap simulation would leak | Signature |
|---|---|---|
| **Cosmic-ray directions** | Space computed on a cubic grid makes fast particles prefer the grid's axes. | above 1.6× the chance rate |
| **Rounding floor** | Finite-precision arithmetic loses tiny additions to a big number. | above 1% off |
| **Unwatched clocks** | Lazy rendering lets clocks nobody observed drift. | above 5% energy drift |
| **Dense-matter collisions** | A collision budget lets crowded particles pass through each other. | above 2% passing through |

## Run it locally

No build step and no dependencies. It is plain HTML, CSS and JavaScript.

```sh
git clone https://github.com/Subzero121800/arewesimulated.git
cd arewesimulated/site
python3 -m http.server 8080
# open http://localhost:8080
```

Or simply open `site/index.html` in a browser.

## Deploy

The site is static. `netlify.toml` publishes the `site/` folder and sets strict security headers (Content Security Policy, frame, referrer and permissions policies).

```sh
netlify deploy --prod            # publishes site/ (see netlify.toml)
```

Any static host works: serve the contents of `site/`.

## Project structure

```
site/
  index.html          the whole app: HTML, CSS and JavaScript in one file
  gravity/, fibonacci/, ...   one folder per topic page, each a single HTML file
  guide/              Guide & FAQ
  disclaimer/         Disclaimer & privacy
  404.html            "This page was never rendered."
  og.png              social preview card (1200×630)
  favicon.svg, favicon.ico, apple-touch-icon.png
  robots.txt, sitemap.xml
docs/                 images for this README and for sharing
tools/build.py        stamps the shared menu, footer, evidence ledger and sitemap into the pages
netlify.toml          publish folder and security headers
```

The pages are served exactly as they sit in `site/`; nothing is built on deploy. `tools/build.py` is an optional
helper (plain Python 3, no dependencies) that keeps the menu, footer, ledger rows and `sitemap.xml` identical
across pages. Run `python3 tools/build.py` after adding a page to its list.

## Sources

The detectors and the "Our universe" table are based on published work:

- Beane, Davoudi and Savage (2012), *Constraints on the Universe as a Numerical Simulation*. [arXiv:1210.1847](https://arxiv.org/abs/1210.1847)
- Fermi LAT and GBM Collaborations (2009), *A limit on the variation of the speed of light arising from quantum gravity effects* (GRB 090510). [Nature, doi:10.1038/nature08574](https://doi.org/10.1038/nature08574)
- Chou et al. (2017), *Interferometric Constraints on Quantum Geometrical Shear Noise Correlations* (Fermilab Holometer). [arXiv:1703.08503](https://arxiv.org/abs/1703.08503)
- Campbell, Owhadi, Sauvageau and Watkinson (2017), *On testing the simulation theory*. [arXiv:1703.00058](https://arxiv.org/abs/1703.00058)
- Bostrom (2003), *Are You Living in a Computer Simulation?* [simulation-argument.com](https://www.simulation-argument.com/simulation.pdf)
- Sandberg, Armstrong and Ćirković (2017), *That is not dead which can eternal lie: the aestivation hypothesis*. [arXiv:1705.03394](https://arxiv.org/abs/1705.03394)
- Hanson (1996), *The Great Filter*. [essay](https://mason.gmu.edu/~rhanson/greatfilter.html)
- Ball (1973), *The Zoo Hypothesis*. [Icarus, doi:10.1016/0019-1035(73)90111-5](https://doi.org/10.1016/0019-1035(73)90111-5)
- Baxter (2001), *The Planetarium Hypothesis: A Resolution of the Fermi Paradox*. [JBIS 54, 210–216](https://bis-space.com/shop/product/the-planetarium-hypothesis-a-resolution-of-the-fermi-paradox/)

## Disclaimer

This is a thought experiment and an educational tool, not a physics result. The odds it shows depend on assumptions you set, and the summaries of published work are simplified. It is not affiliated with any author, institution or experiment it cites. See the full [disclaimer &amp; privacy page](https://arewesimulated.com/disclaimer/).

**Privacy:** everything runs in your browser. No accounts, cookies, forms or analytics. The only third-party request is for the Geist font from Google Fonts.

## Contributing

Corrections to the science summaries, new detectors and accessibility improvements are welcome. Please open an issue first for anything larger than a small fix, and keep the site free of build steps and trackers.

## Support

If the bench made you think, a coffee keeps it running: [buymeacoffee.com/jcinc](https://buymeacoffee.com/jcinc)

## License

[MIT](LICENSE) © 2026 ResilientMind AI LLC | Joseph C McGinty Jr
