---
nrhp_ref: '72000287'
name: Rotheram Mill House
state: delaware
county: new_castle
city: Newark
address: 318 Harmony Rd.
gers_id: 7f7a2dc2-ae4d-41a3-93ea-227434a4f125
overture_version: 2
status: finished
lon: -75.69450632307692
lat: 39.696880307692304
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000287
anchor:
  lon: -75.69450632307692
  lat: 39.696880307692304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000004dc57c2f74ec52c03305210f33d94340601c018173ec52c016f2adb431d9434078d4981073ec52c02ebeb21c32d943402a9611cd72ec52c0e13a10a331d94340d7f6764b72ec52c0cfb5792d32d943404fb747ca71ec52c058fbe02131d943409d9fe23870ec52c0e60bb50133d94340a270879771ec52c0de9e31dd35d94340bf3edfbb72ec52c0c7bebf9c34d943406697b90a73ec52c0bb6c2a4135d94340660ae76473ec52c0bb6c2a4135d94340a17ebcfc73ec52c02194f77134d94340fa25e2ad73ec52c021808a9933d943404dc57c2f74ec52c03305210f33d94340
  bbox:
  - -75.6945914
  - 39.6968119
  - -75.6943495
  - 39.6969563
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000287 — Rotheram Mill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + Photos viewed (front NE exterior, south exterior, NE wall detail). Originally c.1740 storey-and-a-half gambrel brick, raised 1740-1775 to full second storey with attic; front Flemish bond with black headers, pent eaves converted from eaves, stone kitchen adjoining (in poor repair 1775) with three-flue chimney, fireplaces at each end, side doors converted to windows, later two-over-two windows, low pillared porches front/back added later, roof burned/replaced c.1930. Photos: two-storey brick main block, pent-eave band between floors, central door, shuttered sash, end chimneys, lower kitchen ell to west with its own chimney.

## Match decision

Top candidate chosen: exact name 'Rotheram Mill House', score 52.4, dist 12.6 m, area 191.7 m2. Footprint L-shape reads as main block (east, u-0.5..10.1, v-9.2..3.1 in frame at 37.6 deg) + kitchen ell (west/north, u-6.4..2.8, v-4.8..6.9); front NE is the +u face. Anchor unverified.
Chosen GERS 7f7a2dc2-ae4d-41a3-93ea-227434a4f125 v2, score 52.4, dist 12.6 m,
area 191.7 m2, Overture height 5.751767158508301, name "Rotheram Mill House",
evidence ['dist 12.6m', "name-sim 1.00 'Rotheram Mill House'"]. NRHP point [-75.69420579799998, 39.69684900800007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.69450632307692, 39.696880307692304), unverified.
No Mapillary used; NPS nomination photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   pent eaves/cornices/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.4 m. Main eave 6.2 m, ridge 9.4 m (two storeys + attic, Photo front proportions; Overture height 5.75 m is below eave+attic, not used as total). Ell eave 4.6/ridge 7.2 m.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Complexes: only the matched building
is modelled; other contributing buildings are flagged above, not modelled.

## Uncertainties

Anchor unverified; footprint is Overture 2026-12-16.0 as matched. Heights
from photo proportions/storey counts where Overture height is absent or
implausible. Judge review pending (status held).

## Judge reviews

# Judge review — 72000287 Rotheram Mill House (NJ5, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Stone kitchen ell reads as a near-equal second house (tall, dormerless) rather than the lower ell in the south photo.
footprintProblem: none

Justification: Massing/roof 3.5 — two-storey main block plus west/north kitchen ell and gable roofs correct in arrangement; ell eave/ridge (4.6/7.2 m) still bulky against the south exterior photo and its dormers are missing. Openings/bays 3.5 — front NE rhythm is right (five ground openings with central door, three-bay raised upper storey per text/photo), regular and unoverlapped; but rear/side windows are invented where the text says side windows were bricked in except small attic lights, and shutters are absent. Features 3.5 — pent-eave band, end chimneys, ell chimney and pillared front porch present; back porch missing and pent band wraps all sides. Materials/color 3.5 — brick texture/palette for main block, pale stone ell, dark roof; Flemish-bond black headers not expressed (render beige is the renderer's default for the textured wall material). Footprint fit 4.0 — exact-name footprint, L-plan plausibly main block + ell, model rooted in it.
Identity confidence: high — exact name match, 12.6 m, front bay pattern and ell arrangement converge with photos.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
