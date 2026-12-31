---
nrhp_ref: '82001636'
name: Gandolfo Theater
state: arizona
county: yuma
city: Yuma
address: 200 S. 1st Ave.
gers_id: ef5da309-c950-42b3-92dd-d1f9251a168a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.621142
lat: 32.72314083
eave_height_m: 7.5
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001636.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001636.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001636
sculpt: sculpt.py
anchor:
  lon: -114.621142
  lat: 32.72314083
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000039807edfbfa75cc0aff490df915c4040553431b8c1a75cc0c7365fdb915c4040553431b8c1a75cc0cf3351df8d5c404027439fd9bfa75cc0c92e62e98d5c404039807edfbfa75cc0aff490df915c4040
  bbox:
  - -114.6211987
  - 32.7230796
  - -114.6210846
  - 32.7232017
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001636 — Gandolfo Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, main facades from northeast)

1917 Gandolfo Theater, originally three stories, two stories after 1927 fire destroyed most upper floor, fly loft retains original cornice/brickwork segments, parapets corbeled string courses conceal flat roof, rectangular corner elements + central pediment decorative brickwork above main parapet, front facade three bays, central bay deeply recessed segmental arch main entry, side bays offices slightly inset, two-story auditorium behind, overall 50x125 ft. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `ef5da309-c950-42b3-92dd-d1f9251a168a` v2, score 26.5, dist 13.5 m,
area 142.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate 13.5 m, score 26.5, area 142.3 m2, footprint 10.7x13.5 m vs documented 15.2x38.1 m: front fragment only, auditorium depth missing/truncated in Overture; 704 m2 candidate east across 1st Ave rejected wrong side. Identity held, footprint too-small. Margin vs next candidate score: 4.2.
Anchor = footprint ring vertex-mean (-114.62114200, 32.72314083), never the NRHP point
(-114.62097719999997, 32.723281549000035).

## Model / stages / palette / heights

1. Massing: modelled walls u -5.3..5.3 m (east), v -6.7..6.7 m (north) about the
   anchor, front east; two-story parapeted theater front block, three bays, recessed arched entry, pediment/corner elements, fly loft rear.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): two-story auditorium extended west to the documented 125 ft depth with parapet, side openings and fly loft over the rear stage end; stepped central pediment and corner elements enlarged, entry impost band added, brick colour deepened. Depth extension anchored at the front fragment is inference; identity remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 7.5 m / total 8.6 m: Two story + parapet/pediment, fly loft higher, from sheet/photo; Overture height 6.1 m below parapet estimate.
Palette WALL [0.58, 0.36, 0.26, 1], ROOF [0.4, 0.38, 0.36, 1], ACCENT [0.24, 0.26, 0.29, 1], texture brick,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001636 (independent, az2-2 Yuma)

Scores: 2/2/2/3/1 = 2.0
Verdict: HELD
Largest discrepancy: Footprint is only a 10.7x13.5 m front fragment of the documented 50x125 ft theater; two-story auditorium depth is missing.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001636-Text.txt / img/82001636-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001636.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Parapet, corner elements, central pediment and recessed segmental-arch entry are only weakly suggested, fly-loft is a plain box, openings twist, and corbeled string courses/decorative brickwork do not read. Brick palette is plausible. Detail: pediment/corner silhouette and arch must be explicit.

## Re-judge (stage-5, independent)

Final scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Footprint is only a 10.7x13.5 m front fragment of the documented 50x125 ft theater; extending the auditorium to 125 ft is inference anchored at that fragment, so placement/depth remain held.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001636-Text.txt / img/82001636-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Two-story auditorium depth, parapet, fly loft over the rear stage end, stepped central pediment/corner elements and entry are now present and brick is deepened. Three-bay front with deeply recessed segmental-arch entry, corbeled string courses and decorative brickwork still do not read; side openings are sparse bowties.
Regression check: Depth extension/pediment enlargement are documented-form corrections, no invented signage; panelization triangulation regresses facade cleanliness vs stage-3.
