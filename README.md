# Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe

[![make.fun · u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/iuzuka/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/iuzuka/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Entry untuk bounty make.fun [Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce): resep parfum DIY pemula maks 1000 karakter, terinspirasi notes Santal 33, gram per bahan untuk batch 100 gram, langkah mixing/maceration, curing time, dan peringatan patch-test.

## The entry

> Santal 33 at the Kitchen Table — 100 g, ~20% perfume
> You need a 0.1 g scale, beaker and amber bottle.
> Sandalwood oil 8.0 g; cedarwood oil 3.5 g; iris (orris) accord 2.0 g; leather accord 1.3 g; cardamom oil 1.2 g; violet accord 1.0 g; papyrus accord 1.0 g; ambroxan powder 2.0 g; perfumer's alcohol (96% ethanol) 80.0 g. Total: 100.0 g.
> 1. Weigh the oils/accords into the beaker, heaviest first; stir 2 minutes. Sandalwood leads, iris/leather soft.
> 2. Stir ambroxan into the alcohol until dissolved, add slowly, pour into the amber bottle, cap tightly and label with the date.
> 3. Macerate 4 weeks in a cool, dark cupboard: shake gently daily in week 1, then weekly. Paper-strip test at week 2; adjust only after week 4.
> 4. If hazy, chill overnight, coffee-filter into a spray bottle, rest 48 hours.
> Safety: flammable—keep from flames. Patch-test first: dab a little on your inner elbow, wait 24 hours, and do not use it if skin is red, itchy or sore. Avoid eyes, broken skin and children.

988 characters. Fragrance ingredients sum to 20.0 g; with 80.0 g perfumer's alcohol the batch is exactly 100.0 g.

## How to generate it

```sh
python3 main.py
```

Program menulis entry (plus newline) ke `entry.txt` di direktori output: `MAKEFUN_OUTPUT_DIR` bila diset, selain itu `/output` bila writable, selain itu `./output`. Sebelum menulis ada gate: 1–1000 karakter, gram berjumlah tepat 100,0, kedelapan notes (sandalwood, cardamom, iris, violet, ambrox, leather, papyrus, cedar) hadir, dan peringatan patch-test ada. Sesudah menulis, file dibaca ulang dan dibandingkan byte-exact.

## Why these proportions

Sandalwood leads at 8.0 g of the 20 g concentrate so the creamy wood reads first; cedarwood (3.5 g) and ambroxan (2.0 g) give the dry body; iris (2.0 g) and leather (1.3 g) stay soft accents; cardamom (1.2 g), violet (1.0 g) and papyrus (1.0 g) are small enough for a 0.1 g kitchen scale and keep the top bright without turning harsh. The oils/accords are listed heaviest first, while the ambroxan powder is dissolved in the alcohol before combining so it does not stay gritty in the oils, and the bottle is labelled with the date so the four weeks of dark maceration (daily shaking in week 1, then weekly) are easy to track. The 24-hour inner-elbow patch test is stated before any wider use.

## Referral

https://make.fun/r/9p6337rb

## License

MIT
