# Astro Personal 2.3

**English** · [Português do Brasil](README.md)

Calculate a natal chart locally, export it as JSON, and check how the results change when you shift the birth time or switch house systems. Astro Personal combines a Python command-line tool with 24 skills for compatible AI assistants. The skills and most command output are in Brazilian Portuguese.

The astronomical calculations are reproducible. Astrological interpretations are symbolic and have no scientifically established predictive power. Seek qualified advice for medical, financial, legal or professional decisions.

## Try a chart

Use Python 3.10 or later. The base installation includes PySwissEph and IANA time zone data. Some systems need a C/C++ compiler to build PySwissEph.

```bash
git clone https://github.com/falopes-ctrl/astro-personal.git
cd astro-personal
python -m venv .venv
# Linux or macOS
source .venv/bin/activate
# Windows PowerShell users can run .\.venv\Scripts\Activate.ps1 instead
python -m pip install -r requirements.txt
python skills/mapa-natal/scripts/astro2.py --help
```

Start with a fictional birth at noon UTC on the equator. The second command lists global eclipses over a one-year interval.

```bash
python skills/mapa-natal/scripts/astro2.py natal --birth 2000-01-01T12:00 --tz UTC --lat 0 --lon 0
python skills/mapa-natal/scripts/astro2.py eclipses --at 2024-01-01 --end 2025-01-01
```

## What you can explore

| Question | Tools |
| --- | --- |
| What was in the sky at birth? | Tropical charts, aspects, lunar nodes, mean Lilith, the Part of Fortune, dignities and rulerships. Optional schematic SVG. |
| When does an aspect become exact? | Transits, exact aspect calendars, stations, lunations and global eclipses. Local eclipse visibility requires a separate check. |
| How do two charts relate? | Synastry and composite charts. |
| How does a chart change over time? | Solar returns, planetary returns, annual profections and secondary progressions. |
| How do locations or times compare? | Sampled astrocartography lines and electional time comparisons. |

The [skills](skills/) cover topics including career, family, finances, journaling and interpretation review. The [plugin manifest](plugin.json) is for compatible clients. Shortcuts such as `/mapa` and `/sinastria` are conversation prompts. Publication here does not imply a ChatGPT directory listing or endorsement.

## Check the calculations in 2.3

Compare Placidus, whole sign and equal houses, or test sensitivity to birth time. Placidus requires a suitable time and location. For Chiron, Ceres, Pallas, Juno, Vesta and Pholus, install the Swiss Ephemeris data files.

```bash
python -m pip install -r requirements-precision.txt
python skills/mapa-natal/scripts/precision23.py setup
python skills/mapa-natal/scripts/precision23.py status
python skills/mapa-natal/scripts/astro2.py validate --at 2027-07-01T12:00 --tz UTC --backend swiss
python skills/mapa-natal/scripts/astro2.py asteroids --birth 2000-01-01T12:00 --tz UTC --backend swiss
```

Setup downloads about 34 MB of public data. Calculations run locally. Strict Swiss mode requires three verified files. Automatic mode reports when it falls back to Moshier.

The optional Skyfield/JPL DE440s check compares planetary longitudes at the same instant in Terrestrial Time. The project reports a maximum difference of about 0.006 arcseconds across four test dates. This result covers those comparisons only. Houses and asteroids were outside the comparison. See [methods and sources in Portuguese](skills/astro-orquestrador/references/precisao23.md).

## Search your own PDFs

Version 2.2 introduced local keyword search by physical page and a [guide to comparing authors](skills/sintese-multiautor/references/protocolo-original.md). Supply your own PDF and check the matching pages manually.

```bash
python -m pip install -r requirements-documental.txt
python skills/consulta-documental/scripts/biblioteca22.py --pdf book.pdf --query "Saturn"
```

For scanned pages, install Tesseract and the appropriate language pack. For example, add `--ocr --lang por --start 1 --end 10` for the first ten pages in Portuguese. Extracted text stays local and is not saved by the search tool. Books, private indexes and ephemeris binaries are excluded from this repository.

## Tests and contributions

Run the base tests with `python skills/mapa-natal/scripts/test_astro2.py`. Additional tests for [precision and chart features](skills/mapa-natal/scripts/) and [PDF search](skills/consulta-documental/scripts/) use the corresponding dependencies. Fixed-star availability depends on the local Swiss catalog.

[Issues](https://github.com/falopes-ctrl/astro-personal/issues) and pull requests are welcome. Include the command, expected result and astronomical convention. **Use fictional data only.** Birth times, locations and chart results can identify people. AI clients have their own data policies. Report security issues privately to the maintainer.

[Contributing](CONTRIBUTING.md) · [Commands](skills/astro-orquestrador/references/comandos.md) · [Limitations](skills/astro-orquestrador/references/auditoria.md) · [Privacy](PRIVACIDADE.md) · [Terms](TERMOS.md) · [Support](SUPORTE.md) (Portuguese)

## License

Created by Fabio Lopes. Licensed under [GNU AGPL-3.0-only](LICENSE). PySwissEph is an external AGPL dependency. Swiss Ephemeris uses dual licensing. See [licensing references](skills/astro-orquestrador/references/fontes.md). This independent project has no affiliation with or endorsement from Astrodienst, NASA or OpenAI.
