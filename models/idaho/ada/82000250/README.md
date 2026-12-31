---
nrhp_ref: '82000250'
name: Ustick School
state: idaho
county: ada
city: Boise
address: 2971 Mumbarto St.
gers_id: 3f196087-7a72-411b-9c95-004c4b971b83
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.323616
lat: 43.631773
eave_height_m: 7.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000250
sculpt: sculpt.py
anchor:
  lon: -116.323616
  lat: 43.631773
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000092ae997cb3145dc0ba4a77d7d9d0454009f9a067b3145dc081053065e0d04540c7a17e17b6145dc022fdf675e0d04540c7a17e17b6145dc0e7feea71dfd045406c088ecbb8145dc088f6b182dfd04540f5bd86e0b8145dc0fc3905f9d9d0454092ae997cb3145dc0ba4a77d7d9d04540
  bbox:
  - -116.323784
  - 43.631648
  - -116.32345
  - 43.63185
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000250 — Ustick School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

two-story cream-colored brick, cedar-shingled roof with gabled and hipped sections, pyramidal bell tower, flag pole and attic dormer vent, Colonial Revival entrance porch with denticulated eaves on Ionic columns, round arch inset front door, seven-foot double-hung sash; gabled gymnasium added west then dismantled 1967-1982. Photo view from north-northwest.

## Match decision

Chosen 3f196087 dist5.5 area540m2 L-outline 26.5x22.1m includes large c.1993 residential addition documented in 2019 Ustick survey; original four-room school inset at documented/photo scale on demoted plinth, later addition not modelled as historic mass. Hence too-big. Extant as residence/apartments.
Anchor = footprint ring vertex-mean (-116.323616, 43.631773), never the NRHP point
(-116.32338589199998, 43.631676140000025).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -1.0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.0 m / total 11.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.84, 0.78, 0.66, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Original plan dimensions estimated from photo; flagpole omitted above total height.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000250 Ustick School (stage-3)
Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Pyramidal bell tower is a token roof dormer and Colonial entrance porch a flat slab; original school sits inset on an oversized plinth.
footprintProblem: too-big
Evidence: NPS/photo: two-story cream brick, cedar-shingled gabled/hipped roof, pyramidal bell tower/flagpole, denticulated Ionic entrance porch, round-arch door, seven-foot sash. Render: two-story cream-brick mass and tall windows present, roof sections muddled, arch/columns weak. Footprint includes c.1993 addition, cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: original school sits inset on the oversized addition footprint and the pyramidal bell tower/flagpole read as a small cupola
footprintProblem: too-big
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (cream brick mean [0.81,0.75,0.63]) at az45/225 against the NPS photo. Two-storey tall-sash mass, columned entrance porch and dormers are present but gabled/hipped roof sections are muddled; too-big caps footprint fit at 2.
