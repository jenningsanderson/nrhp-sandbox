---
nrhp_ref: '83002382'
name: Olley, Thomas, House
state: idaho
county: lincoln
city: Shoshone
address: 522 N. Apple St.
gers_id: 1f930e7e-8c6c-4486-8911-6faac8a63e0d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.40630250000001
lat: 42.941156500000005
eave_height_m: 3.9
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002382
sculpt: sculpt.py
anchor:
  lon: -114.40630250000001
  lat: 42.941156500000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000023a298bc019a5cc0215c01857a78454023a298bc019a5cc0d68ee21c757845401842cefbff995cc0d68ee21c757845401842cefbff995cc0215c01857a78454023a298bc019a5cc0215c01857a784540
  bbox:
  - -114.406356
  - 42.941074
  - -114.406249
  - 42.941239
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002382 — Olley, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged HELD), `stage-5.gltf`
(judge fix round, = candidate). No stage-4 (judge gate scores stage 3).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story approx 35x40 ft, basement, steep gable roof, small narrow gable dormer centred each side, dark-gray shingle gables, pair of windows centred in each gable, ~33x8 ft shed porch on gable front with half stone columns at corners/flanking centred entrance, concrete stoop, tapered white wooden columns on stone piers, facade pair of 1/1 sash each side of door offset right, stone relieving arches curved heads, 8x18 ft shed rear addition. Photo from southwest viewed.

## Match decision

Top 329 m2 merged complex east rejected; chosen 1f930e7e 18.3x8.7 m at 15.3 m: depth converges with porch+house+rear addition, width narrower than documented 10.7 m. Assumptive reassignment, unsure-match; west candidate 11.7x8.3 m also possible. Chosen GERS `1f930e7e-8c6c-4486-8911-6faac8a63e0d` v2, score 24.7, dist 15.3 m, area 159.0 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.406302500, 42.941156500), never the NRHP point (-114.40645797699995, 42.940958015000035).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u at 90.0 degrees, 18.3x8.7 m
   footprint envelope, roof/massing per nomination (see sculpt.py `massing`).
2. Openings/features: plain sash/shop/door/arch openings with documented
   counts, no X/star muntins (see `openings`).
3. Refinement: bands, piers/columns, chimneys, steps, dormers as documented
   (see `refinement`); lettering/signage not modelled.

Eave 3.9 m/total 7.8 m steep 1.5-story gable from photo.
Wall [0.17, 0.15, 0.14, 1], roof [0.34, 0.3, 0.26, 1], accent [0.08, 0.11, 0.14, 1], texture stone;
wall baseColorFactor set so colour reads without beige texture.
Gaps: Identity among candidates unverified; front at south end (u-). Mapillary not used.

## Stage 5 fix (after HELD stage-3 judge, mean 2.80, footprintProblem: unsure-match)

Dormers projecting clear each slope, larger/seated; half stone piers + tapered white columns seated; side openings two plain sash/side; 8x18 ft rear shed shrunk/darkened; dark-grey shingle gables; chimney raised. Identity unverified; cap: unsure-match.

Ship everything, quality noted; verdict remains HELD until re-judge.

## Judge reviews

# Judge — 83002382 Olley, Thomas, House (stage-3, independent)

Method: rendered `rounds/stage-3.gltf` in 4 rotations (0/90/180/270, depth-buffered), compared with nomination Section 7 text and Photos sheet in cache-tranche2-14, and README match record. No sculpt.py/README edited.

Assessment: Steep gable, gable-front shed porch with columns, pair of gable windows, facade door with paired sash and dark lava walls are recognisable. But dormers centred each side barely project, porch columns lack half stone columns/piers and tapered white shafts, side walls get three tall arched windows each without clear evidence, dark-grey shingle gables not differentiated, chimney stub. Footprint narrower than 35x40 ft and identity unsure-match, capped.

Fix instructions: 1. Verify identity (chosen vs west candidate) before pass. 2. Build small narrow gable dormers projecting from each roof slope. 3. Stone piers/half-columns with tapered white columns on porch. 4. Correct side openings to text/photo, shrink/darken 8x18 ft rear shed addition.

Scores: 3.5/3/2.5/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Side gable dormers are buried tiny triangles; rear shed addition is an oversized cream block.
footprintProblem: unsure-match

Final scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Side dormers remain tiny roof nubs and identity remains unsure-match.
footprintProblem: unsure-match
