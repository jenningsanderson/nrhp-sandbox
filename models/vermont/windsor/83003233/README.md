---
nrhp_ref: '83003233'
name: South Reading Schoolhouse
state: vermont
county: Windsor
city: South Reading
address: Felchville-Tyson's  Corner Rd.
gers_id: 0f4a4d58-dd23-473c-8db5-9c5035f0283d
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented 40x26ft
  plan, wood shed, open double-tier louvered belfry, tall sash, slab steps, date stone and ridge chimney
  now read, no regression; still held: snecked ashlar is flat taupe with no stone texture, shed is a blank
  cream volume, belfry louvers are dark slabs.'
lon: -72.59412285
lat: 43.4761271
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003233
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented 40x26ft
    plan, wood shed, open double-tier louvered belfry, tall sash, slab steps, date stone and ridge chimney
    now read, no regression; still held: snecked ashlar is flat taupe with no stone texture, shed is a
    blank cream volume, belfry louvers are dark slabs.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3
  - 3
footprint_problem: footprint excludes shed/belfry projection, modelled per Section 7, flagged
sculpt: sculpt.py
anchor:
  lon: -72.59412285
  lat: 43.4761271
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0817f00082652c0021d9c3ef1bc4540ecb078a0042652c0f04119f4efbc454075c53137042652c043209738f2bc45404a963897072652c054fb1983f3bc4540c0817f00082652c0021d9c3ef1bc4540
  bbox:
  - -72.5942384
  - 43.4760728
  - -72.5940073
  - 43.4761814
publishable: false
---

# 83003233 — South Reading Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.6/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Rectangular 2.5-story gable-roof stone schoolhouse, snecked ashlar gneiss slabs over rubble, 26x40ft two-by-four bays ridge parallel long side (Section 7).
- 1.5-story wood shed west elevation; wood louvered double-tier belfry pyramid wood-shingle roof crowns ridge.
- 6/2 sash, stone slab steps, 'Built 1834' east gable stone, small brick ridge chimney east end. Photos viewed.

## Match decision

confident (named, 1.4m, score 63.6). Chosen 0f4a4d58-dd23-473c-8db5-9c5035f0283d score 63.6, dist 1.4m,
area 137.0m2, Overture height 4.733572959899902, name 'South Reading Schoolhouse',
evidence ['dist 1.4m', "name-sim 1.00 'South Reading Schoolhouse'"]. Anchor = footprint ring vertex-mean
(-72.59412285, 43.4761271), never the NRHP point [-72.59424197999994, 43.47615315000007].
Footprint problem: footprint excludes shed/belfry projection, modelled per Section 7, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 9.0m, belfry 12.2m; Overture height 4.7m ML error ignored.
4. Judge gate (stage 3, HELD mean 2.6/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Schoolhouse rebuilt to its documented 40x26 ft two-by-four-bay plan, wood shed in light trim (not stone), double-tier open louvered belfry (corner posts, louver slats, pyramid wood-shingle cap) replacing the solid cap, tall 6/2 sash with stone lintels, slab steps to the east entrance, plain 1834 date-stone panel on the east gable and small brick ridge chimney at the east end.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
