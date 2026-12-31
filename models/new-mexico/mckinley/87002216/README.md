---
nrhp_ref: '87002216'
name: Palace Hotel
state: new-mexico
county: mckinley
city: Gallup
address: 236 W. Sixty-sixth Ave.
gers_id: 7209c8f7-6bae-4f58-a1e6-45c72ad1bad8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.7434929
lat: 35.52756225
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002216
sculpt: sculpt.py
anchor:
  lon: -108.7434929
  lat: 35.52756225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008fc360fe8a2f5bc08b321b6492c34140ad4786c1a12f5bc05ddf878384c34140e4631cc89f2f5bc0b5e78dee7bc34140c6dff604892f5bc0b9bb73cd89c341408fc360fe8a2f5bc08b321b6492c34140
  bbox:
  - -108.7442478
  - 35.5272196
  - -108.742738
  - 35.527905
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002216 — Palace Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1912 two-story modified Richardsonian Romanesque sandstone, hipped roof hidden by parapet with dentilated cornice, three chimneys SW, facade two arched upper windows + small central rectangular, west side arched/rectangular mix, two large arched street openings with awnings. Photo (in 87000879 file) viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `7209c8f7-6bae-4f58-a1e6-45c72ad1bad8` v2, score 90.0, dist 0.0 m,
area 4238.1 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 90.0 point-in-footprint but footprint is whole row block (4238m2); Palace corner portion modelled at NRHP point, flagged.
Anchor = footprint ring vertex-mean (-108.7434929, 35.52756225), never the NRHP point
(-108.74399075399998, 35.52746455600004).
Footprint problem: merged block footprint; portion extent approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×24 m main block on footprint axes
   (u at 20°, front at +v, centre offset -59,-3), roof hip, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 6 side bays, 2 floor(s), arch openings, door at t=0.65.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 11.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: correct swapped photo used: facade narrowed 20m to 13m, two large arched upper windows + small centre, two arched street openings with sloped bracketed awnings/valances (floating slabs removed), dentilated parapet hiding hip. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
sandstone stone texture/colour via baseColorFactor, hip lowered behind parapet; merged row-block extent unchanged, portion demoted to documented facade/side only. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
