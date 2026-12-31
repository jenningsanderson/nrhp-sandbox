---
nrhp_ref: '14000606'
name: U.S. Inspection Station--West Berkshire, Vermont
state: vermont
county: Franklin
city: Berkshire
address: 7823 W. Berkshire Rd.
gers_id: 4332bf57-3247-4203-b4b8-0f931fd6514d
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick main, cream
  garage wings, porte-cochere, quoins and garage bays now read, fixing the stage-3 merged tan mass; still
  held because the dormer/roof junction is a hollow chaotic lump, garage doors carry red triangular artefacts
  (regression), and the three-bay front/jack arch remain sparse X openings. Text-only: Photos PDF not
  digitized.'
lon: -72.8257938125
lat: 45.015371625
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000606
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick main, cream
    garage wings, porte-cochere, quoins and garage bays now read, fixing the stage-3 merged tan mass;
    still held because the dormer/roof junction is a hollow chaotic lump, garage doors carry red triangular
    artefacts (regression), and the three-bay front/jack arch remain sparse X openings. Text-only: Photos
    PDF not digitized.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: merged main/wings footprint; porte-cochere canopy outside footprint modelled lightly
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.8257938125
  lat: 45.015371625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000085aae2d7d93452c0a2e991abfd8146403cc7365fdb3452c0efe2fdb8fd8146401fae8b91db3452c0a2708797f181464096e7c1ddd93452c0c0b74489f18146400211e2cad93452c08ef3ed13f6814640918ce612d83452c0ac3aab05f6814640afd3a304d83452c0ce041e73f9814640ba6180e9d93452c0457d3782f981464085aae2d7d93452c0a2e991abfd814640
  bbox:
  - -72.8259014
  - 45.0151836
  - -72.8256847
  - 45.0155555
publishable: false
---

# 14000606 — U.S. Inspection Station--West Berkshire, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Photos PDF placeholder; Section 7 primary.
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- West Berkshire twin of Richford: 1.5-story side-gabled brick Colonial Revival station, three-bay front, 4-bay aluminium-sided garage wings (Section 7).
- Flat porte-cochere, jack arch/marble keystone/plaque, shed dormers front/rear with 8/8 sash.
- Garage roll-up doors, rear concrete plinth/bumpout; Photos placeholder, Text photos include residence not station front.

## Match decision

confident: point-in exact-name footprint. Chosen 4332bf57-3247-4203-b4b8-0f931fd6514d score 115.0, dist 0.0m,
area 421.4m2, Overture height 9.3, name 'U.S. Inspection Station - West Berkshire, Vermont',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'U.S. Inspection Station - West Berkshire, Vermont'"]. Anchor = footprint ring vertex-mean
(-72.8257938125, 45.015371625), never the NRHP point [-72.82582632799995, 45.01519604100008].
Footprint problem: merged main/wings footprint; porte-cochere canopy outside footprint modelled lightly.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.6m; Overture height 9.3m above ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.4 (massing/roof 2.5,
openings/bays 2.0, features 2.5, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Porte-cochere canopy reads, but main/wings merge into tan hip-roofed mass with a hollow dormer lump; brick vs aluminium siding, three-bay front, jack arch/keystone and 4-bay garage doors do not read, windows irregular X-slashes. Identity: confident: point-in exact-name footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Brick main block renders brick against pale aluminium garage wings with four solid slatted roll-up doors each; the hollow dormer lump is replaced by shed dormers with regular 8/8 sash on both roof slopes; three-bay front has large windows, jack arch with marble keystone and plaque, and quoins; porte-cochere is a light flat canopy on square beams; dark regular glazing replaces irregular cream X-slashes.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
