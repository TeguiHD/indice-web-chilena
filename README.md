# Chilean Web Index

How the websites of 809 Chilean public institutions and universities treat the people who use them: speed, accessibility, security headers, protection against forged email, trackers and search visibility. One row per institution, measured one by one.

[Browse it](https://devnico.cl/indice-web-chilena), [headlines and tables by region](https://devnico.cl/indice-web-chilena/prensa), [method](https://devnico.cl/indice-web-chilena/metodologia) (in Spanish)

## Files

| File | What it holds |
| --- | --- |
| [`data/2026-12.csv`](data/2026-12.csv) | Current edition: scores, web vitals, twelve yes/no checks and seven dimensions |
| [`data/2026-12.json`](data/2026-12.json) | The same, plus every accessibility failure found on each site |
| [`data/2026-11.csv`](data/2026-11.csv), [`.json`](data/2026-11.json) | First edition, with 442 institutions |
| [`data/correo-2026-12-27.csv`](data/correo-2026-12-27.csv) | DMARC policy of 707 domains on November 24 and again on December 27, 2026 |

All sites in the current edition were measured on November 23 and 24, 2026 with Lighthouse 13.4.1 emulating a phone. 761 answered; the other 48 are listed as `sin-respuesta`.

## What a month changed

On November 24, 284 of the 707 domains asked mail servers to quarantine or reject forged messages. On December 27 it was still 284: two started and two stopped.

```bash
python3 seguimiento.py
```

## Main columns

| Column | Meaning |
| --- | --- |
| `categoria`, `region`, `comuna` | Type of institution and where it is |
| `nota_general` | Overall score, 0 to 100 |
| `dim_velocidad` … `dim_directorios` | The seven dimensions: speed, search, AI readiness, security, email, privacy, directories |
| `rendimiento`, `accesibilidad`, `buenas_practicas`, `seo` | Lighthouse scores |
| `lcp_ms`, `tbt_ms`, `cls`, `peso_bytes`, `pedidos` | Load times, layout shift, bytes and requests |
| `control_*` | 1 if the check passes: HTTPS, redirect, HSTS, CSP, framing, `nosniff`, referrer, `lang`, title, description, viewport, image alt |
| `fallas_accesibilidad` | Ids of the axe rules that fail |

## Limits

Each site was measured once, from one location in Chile. A single run of Lighthouse can vary by several points, so compare groups before ranking neighbors. If a figure about your institution is wrong, [write to me](mailto:contacto@devnico.cl) and I'll measure it again.

## Use it

Data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite it as:

> Lopetegui, Nicoholas (2026). *Índice de la Web Chilena*, December 2026 edition. https://devnico.cl/indice-web-chilena
