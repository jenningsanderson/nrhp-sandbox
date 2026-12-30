---
nrhp_ref: '01000224'
name: Congregational Church--Grand Isle
state: vermont
county: Grand Isle
city: Grand Isle
address: 12 Hyde Rd.
gers_id: f06c3331-5083-47e3-853a-0c5246e313af
status: finished
held_reason: null
footprintProblem: oversize
lon: -73.2955533
lat: 44.722579575
eave_height_m: 7.8
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000224
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: d02e5bb5-10b5-4293-81a1-24e793446d77 (stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -73.2955533
  lat: 44.722579575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee85b828e95252c04d9aab8b805c4640cfed6f1aec5252c06b2920ed7f5c4640db560e88eb5252c06e275b6e7a5c4640faee5696e85252c0bbd80f0c7b5c4640ee85b828e95252c04d9aab8b805c4640
  bbox:
  - -73.2956606
  - 44.7224863
  - -73.295446
  - 44.7226729
publishable: true
---

# 01000224 — Congregational Church--Grand Isle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; independently judged HELD, mean 3.20/5,
see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4 geometry, judge gate). Stage-5 = candidate, verified
by no-argument `uv run python sculpt.py` exit 0 with candidate/stage-5 hash
match on 2026-12-30, rendered against the nomination photos, with a
regression/detail check against stage 3. **Stage-5 pending independent
re-judge; no self-score claimed.** footprintProblem: oversize

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- 1853-54 Greek Revival gable-front brick church (seven-course American bond), 3x3 bays, monumental wooden entrance portico, central two-stage bell tower and octagonal spire.
- Main body stated 30x48 ft on gray marble watertable/cut stone foundation, brick corner pilasters with wooden capitals; dark gray slate roof, moderate slope, portico an extension of the roof line.
- Pedimented portico: full entablature, clapboard tympanum with louvered triangular vent, four fluted wooden Doric columns on square marble bases.
- Tower: clapboard first stage with corner pilasters/entablature, smaller louvered belfry, cone-shaped octagonal spire, weathervane; spire height roughly equals both tower stages combined.
- Nine colored-glass memorial windows: tall rectangular with marble lintels, 2 front flanking door, 3 each east/west, smaller segmental-arch rear centre; white trim; paneled front door under portico with stairs.

## Match decision

Chosen f06c3331 score90 point-in-footprint, name 'United Methodist Church'; outline 18.8x14.4m is oversize vs stated 30x48ft body (portico included, width still large) - footprintProblem oversize, model rooted in outline. Rejected d38b4398 Grand Isle Free Library 33m east. Anchor = footprint ring vertex-mean (-73.2955533, 44.722579575),
never the NRHP point (-73.29560034999997, 44.72263569800003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.8m/ridge 10.6m/spire 19.5m from photos (spire roughly equals tower stages+pediment per nomination); Overture height 10.1m near ridge.
4. Judge gate (stage 3, HELD mean 3.20/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Body remodelled from the oversize 18.8x14.4 m outline to the documented 30x48 ft (9.14x14.63 m), centred on the anchor, with a 2.8 m-deep portico; four Doric columns on marble bases at v=+/-1.3/3.9 m (was +/-2/6 m); louvered triangular tympanum vent replaces the disc; entablature band, clapboard tympanum, tower/belfry louvers. Outline remains flagged oversize and the anchor unverified; the model no longer fills the outline.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
