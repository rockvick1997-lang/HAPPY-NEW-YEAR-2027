# Your 2027, from the stars

An interactive New Year greeting with an astrologer, for iPhone, Android and computers.

**[Open it](https://rockvick1997-lang.github.io/HAPPY-NEW-YEAR-2027/)**, turn your sound on, and light the lamp.

![An astrologer in a saffron turban sits between brass lamps under a zodiac wheel](preview.jpg)

## What it does

- Opens with a welcome by name from the AI Baba, on screen, and a spoken new year greeting
- Asks for a name, date of birth and time of birth, then turns a brass zodiac wheel to the sky of that moment
- Places nine grahas on the wheel and finds the Moon sign (rashi) and birth star (nakshatra)
- Looks back first: the weekday and moon of the birth, then up to three dated periods found from the past movements of Saturn, Jupiter and Rahu, each answered with "Yes, I remember" or "Not really"
- Wishes a happy new year in gold dust and fireworks, with a live countdown
- Opens a 2027 reading on palm leaves: work, money, love, peace of mind and a month-by-month strip
- Saves the reading as a picture, and makes a named link to send on WhatsApp

## How it is built

- One HTML file: SVG and Canvas for the scene, Web Audio for the tanpura, santoor and bells
- Planet positions are calculated on the device in the sidereal zodiac (Lahiri ayanamsa)
- The month strip scores each month of 2027 from the transits of the Sun, Jupiter, Saturn and Mars counted from the Moon sign
- The birthplace is not asked, so the time of birth is read in the device's time zone and no rising sign is shown
- Names and birth details never leave the device. An anonymous counter records only that a step was reached
- Supports reduced motion and keyboard use

## Credits

Built by [@rockvick1997-lang](https://github.com/rockvick1997-lang), AI-assisted. The spoken lines use a computer-made voice (Kokoro, Apache 2.0). Planet calculations use Astronomy Engine (MIT, see `THIRD-PARTY.txt`). Fonts: Rozha One, Mukta and Great Vibes (SIL Open Font License). Tune: "Auld Lang Syne", traditional.

## Contributing

Ideas, fixes and translations are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), or [open an issue](https://github.com/rockvick1997-lang/HAPPY-NEW-YEAR-2027/issues/new/choose).

The parts are in `src/`, and `python3 build.py` joins them into `index.html`.

## Permission

You are welcome to open the greeting and share its link. You may fork the project to suggest improvements. Please do not republish or reuse it anywhere else: see [LICENSE](LICENSE).
