# How to help

Thank you for improving this greeting. You do not need to be an expert: a spelling fix or a clear bug report helps too.

## Report a problem or share an idea

[Open an issue](https://github.com/rockvick1997-lang/HAPPY-NEW-YEAR-2027/issues/new/choose). Please do not post anyone's real birth details.

## Change something

1. Press **Fork** at the top of the repository page.
2. Edit the files in `src/`. Do not edit `index.html` by hand, because the build overwrites it.
3. Run `python3 build.py`. It needs Python 3 and nothing else.
4. Open `index.html` in a browser and go from the lamp to the end of the reading.
5. Commit your change with the new `index.html`, and open a pull request that says what changed and how you checked it.

## Where things are

| File | What it holds |
|---|---|
| `src/page.html` | Page structure and styles |
| `src/app.js` | Scene, sound, questions, past years and reading |
| `src/data.js` | Signs, birth stars and all the reading text |
| `src/astro.js` | Planet positions, the source of `sky.min.js` |
| `src/fonts/`, `src/voice/` | Fonts and spoken lines |

To rebuild `sky.min.js`: `npm install astronomy-engine@2.1.19 esbuild`, then `npx esbuild src/astro.js --bundle --minify --format=iife --global-name=Sky --target=safari14.1,chrome80 --outfile=src/sky.min.js`.

## Ideas to start with

- Translate the page and readings into Hindi or another language
- Test on a real phone and report what looks or sounds wrong
- Ask for a place of birth, so that time zones abroad are right
- Improve keyboard and screen reader use

## Ground rules

- Keep it one page that works on iPhone (iOS 14.5 or later) and Android, with no outside libraries at run time
- Names and birth details must never leave the visitor's device
- Readings stay kind: nothing about illness, death or guaranteed money
- Write your own text, and do not copy it from astrology sites or apps
- Be respectful to everyone

By contributing, you agree to the terms in [LICENSE](LICENSE).
