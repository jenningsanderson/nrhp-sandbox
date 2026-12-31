---
nrhp_ref: '74000354'
name: New Avenue Hotel
state: vermont
county: Caledonia
city: St. Johnsbury
address: Roughly bounded N and S by Railroad St. and Canadian Pacific RR tracks
gers_id: dc768641-9bea-4ff0-91d0-4c113efe5088
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix lands:
  L-plan completed with west annex, semi-cylindrical tower with arched entrance/plate glass/paired upper
  windows/flat cap, bays of four between pilasters with stone bands and arcaded 4th story, glazed oriel,
  brick colour. Remaining: cream window groups merge into checkerboard panels, storefronts token, cornices/dentils
  absent, annex extends beyond the partial chosen footprint and identity is assumptive-nearest, so footprint
  fit cannot pass.'
lon: -72.0163661
lat: 44.416951925
eave_height_m: 12.8
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000354
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix lands:
    L-plan completed with west annex, semi-cylindrical tower with arched entrance/plate glass/paired upper
    windows/flat cap, bays of four between pilasters with stone bands and arcaded 4th story, glazed oriel,
    brick colour. Remaining: cream window groups merge into checkerboard panels, storefronts token, cornices/dentils
    absent, annex extends beyond the partial chosen footprint and identity is assumptive-nearest, so footprint
    fit cannot pass.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
footprint_problem: 'partial footprint: rectangle covers main block/tower corner only; west annex/L arm
  not in chosen footprint, tower modelled at SE corner of rectangle'
sculpt: sculpt.py
anchor:
  lon: -72.0163661
  lat: 44.416951925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d7ba794f0a0152c07b736ec9603546409af27c610d0152c00a14b18861354640d56652f90d0152c065cd7e935c354640122f4fe70a0152c0426d65d35b354640d7ba794f0a0152c07b736ec960354640
  bbox:
  - -72.0164779
  - 44.4168648
  - -72.0162543
  - 44.417039
publishable: false
---

# 74000354 — New Avenue Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 4-story brick hotel (1896-97), L-shaped plan fronting Railroad St and Eastern Ave, modified Richardson Romanesque district row: denticulated/arcaded cornices, stone lintels/sills (nomination description).
- Main entrance through semi-cylindrical tower c.30ft diameter recessed at SE corner (tower 5th story + conical roof removed 1950s, now flat at main roof line).
- Upper windows in bays of four between plain brick pilasters, continuous stone sills/lintels, recessed spandrel panels, arcaded 4th story, recessed oriel in central Railroad St bay; storefronts at grade.

## Match decision

assumptive-nearest (3.2m, commercial class; no name on footprint) — footprint is a 17.0x15.1m rectangle, only part of documented L-plan. Chosen dc768641-9bea-4ff0-91d0-4c113efe5088 score 36.8, dist 3.2m,
area 258.5m2, Overture height 9.4, name None,
evidence ['dist 3.2m']. Anchor = footprint ring vertex-mean
(-72.0163661, 44.416951925), never the NRHP point [-72.01621855999997, 44.41699655200006].
Footprint problem: partial footprint: rectangle covers main block/tower corner only; west annex/L arm not in chosen footprint, tower modelled at SE corner of rectangle.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 12.8m from 4 stories; Overture height 9.4m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.4 (massing/roof 2.5,
openings/bays 2.5, features 2.5, materials/color
2.5, footprint fit 2.0). Largest discrepancy:
Only a 17.0x15.1m rectangle of the L-plan hotel is modelled (west annex/L arm absent from the chosen footprint), so the long Railroad St/Eastern Ave facades in photo 3 are missing; the semi-cylindrical entrance tower is a blank cylinder with no entrance or windows, upper fenestration is four uniform windows per face instead of bays of four between pilasters with arcaded fourth story, the oriel is a single huge arch, and walls render tan, not brick. Identity: assumptive-nearest (3.2m, commercial class; no name on footprint) — footprint is a 17.0x15.1m rectangle, only part of documented L-plan. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): L-plan completed with the west annex arm (four stories, same bay system) so the long Railroad St/Eastern Ave facades read; semi-cylindrical entrance tower given a ground-floor arched entrance, plate glass between cast-iron pilasters, paired windows each upper floor and a flat cornice cap (5th story/conical roof removed 1950s); upper fenestration rebuilt as bays of four windows between brick pilasters with continuous stone sills/lintels, recessed spandrel panels and an arcaded fourth story; central oriel modelled as a projecting glazed bay with corbels instead of one huge arch; storefronts at grade; brick reddened with wall colour as baseColorFactor (was rendering tan). Annex extends beyond the partial chosen footprint, which covered only the main rectangle/tower corner.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
