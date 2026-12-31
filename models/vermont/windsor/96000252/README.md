---
nrhp_ref: '96000252'
name: Reading Town Hall
state: vermont
county: Windsor
city: Reading
address: Jct. of VT 106 and Pleasant St.
gers_id: e023b83f-3aa1-4eb3-9339-daeebd173fc4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gambrel bellcast
  roof in two slopes with flared half-story, invented portico removed, pilastered entablature entrance
  and single gable windows now read, no regression; still held: shingles render striped taupe vs dark
  photo walls, lettering band is unlettered ticks.'
lon: -72.53746447500001
lat: 43.4556296
eave_height_m: 7.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000252
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Gambrel bellcast
    roof in two slopes with flared half-story, invented portico removed, pilastered entablature entrance
    and single gable windows now read, no regression; still held: shingles render striped taupe vs dark
    photo walls, lettering band is unlettered ticks.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 2.5
  - 3.5
footprint_problem: gambrel approximated gable + flared band, flagged
sculpt: sculpt.py
anchor:
  lon: -72.53746447500001
  lat: 43.4556296
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074aac65c632252c04c906c0954ba45409b2ed516682252c04c1aa37554ba45402a17cf45682252c0a186ca1a50ba4540cdf22b8c632252c0a2fc93ae4fba454074aac65c632252c04c906c0954ba4540
  bbox:
  - -72.5376143
  - 43.4555567
  - -72.5373146
  - 43.4557025
publishable: false
---

# 96000252 — Reading Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.9/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1911 Colonial Revival town hall, large shingled barn-like 2.5-story 3x7-bay rectangular c.80x48ft, gambrel bellcast roof gable front east (Section 7).
- East main entrance double doors double pilasters full entablature gold lettering above; shingle first two stories staggered, half-story random pattern flared overhang.
- Single gable-end windows center east/west half story. Photos viewed.

## Match decision

confident (named, 8.5m, score 56.5); footprint 23.4x14.8m matches 80x48ft. Chosen e023b83f-3aa1-4eb3-9339-daeebd173fc4 score 56.5, dist 8.5m,
area 346.1m2, Overture height 6.008907794952393, name 'Reading Town Hall',
evidence ['dist 8.5m', "name-sim 1.00 'Reading Town Hall'"]. Anchor = footprint ring vertex-mean
(-72.53746447500001, 43.4556296), never the NRHP point [-72.53721049499995, 43.45567049600004].
Footprint problem: gambrel approximated gable + flared band, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/gambrel top 11.4m; Overture height 6.0m under-read.
4. Judge gate (stage 3, HELD mean 2.9/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Gambrel bellcast roof built in two slopes (steep lower, shallow upper) with flared shingle half-story band, invented portico slab removed, east entrance given double pilasters, full entablature and a plain lettering band (unlettered ticks), single centre gable windows east and west, shingle-course bands on the first stories; window accent darkened.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
