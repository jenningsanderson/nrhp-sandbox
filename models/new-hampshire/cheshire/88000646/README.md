---
nrhp_ref: 88000646
name: Todd Block
state: new-hampshire
county: cheshire
city: Hinsdale
address: 27--31 Main St.
gers_id: a3af3eab-d4b6-4d3a-8945-aec29f451be9
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-12): CONFIDENT identity, FRAGMENT footprint
  identity_held: a3af3eab point-in-footprint score90.0 dist0, but 101.4m2 ML fragment
  (8.8x11.8m) vs documented 39x56ft front block + 96x42ft IOOF Hall; no candidate
  covers complex. Modelled front block compressed into... footprint fit 2 (JUDGE,
  mean 3.4 HELD)'
lon: -72.49201224000001
lat: 42.78682704
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000646
sculpt: sculpt.py
anchor:
  lon: -72.49201224000001
  lat: 42.78682704
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae388bcd7d1f52c0bb833353b56445400e19ea0b7c1f52c0af795567b56445400e30f31d7c1f52c01e3d34e2b8644540ae4f94df7d1f52c02a4712ceb8644540ae388bcd7d1f52c0bb833353b5644540
  bbox:
  - -72.4920577
  - 42.7867836
  - -72.4919462
  - 42.7868922
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-12): CONFIDENT identity, FRAGMENT
    footprint identity_held: a3af3eab point-in-footprint score90.0 dist0, but 101.4m2
    ML fragment (8.8x11.8m) vs documented 39x56ft front block + 96x42ft IOOF Hall;
    no candidate covers complex. Modelled front block compressed into... footprint
    fit 2 (JUDGE, mean 3.4 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000646 — Todd Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: point-in fragment footprint undersize vs documented dimensions; IOOF Hall omitted; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Evidence read/viewed: NPS Section 7 (detailed) + Photos 1,3 (south facade, SE view). Todd Block 1862: rectangular 2-story Second Empire commercial block 39x56ft, concave mansard slate roof, pedimental dormers (3 facade, 4 each side), full 2-story south porch turned posts/brackets, 5-bay facade, storefronts flanking center entry, 2/2 sash, corner pilasters, olive-brown on ochre with Chinese-red details; IOOF Hall 1895 3-story gabled 96x42ft attached rear (north) with Queen Anne 2nd-story east porch - outside chosen footprint fragment, not modelled.

## Match decision

CONFIDENT identity, FRAGMENT footprint identity_held: a3af3eab point-in-footprint score90.0 dist0, but 101.4m2 ML fragment (8.8x11.8m) vs documented 39x56ft front block + 96x42ft IOOF Hall; no candidate covers complex. Modelled front block compressed into fragment, IOOF Hall omitted, flagged.
Chosen GERS `a3af3eab-d4b6-4d3a-8945-aec29f451be9` v4, score 90.0, dist 0.0 m, area 101.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.49201224000001, 42.78682704), never the NRHP point (-72.49201252799998, 42.786885434000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.
5. Fix round (stage-5): hip roof replaced with concave mansard (steep lower stage flattening to flat cap), pedimental dormers corrected to documented 3 facade / 4 each side, attached 3-story IOOF Hall modelled to rear (north) with Queen Anne 2nd-story east porch at fragment-compressed scale beyond fragment footprint. Front block still compressed vs documented 39×56 ft. Judge 3/4/4/4/2=3.4 HELD, footprintProblem fragment.

Heights eave 7.0 m / total 10.4 m from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 88000646 Todd Block
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Obtain fuller footprint for 39x56 ft block plus 96x42 ft IOOF Hall; replace hip roof with concave mansard.
footprintProblem: fragment
Two-story ochre Second Empire block with 5-bay facade, storefronts flanking center entry, full 2-story south porch and pedimental dormers is recognizable.
Dormers are 3 front/3 per side vs documented 3/4/4; porch columns/rail and corner pilasters present.
Roof is a hip, not concave mansard, and block is compressed into 8.8x11.8 m fragment vs documented 39x56 ft.
Attached 3-story IOOF Hall is omitted entirely, so footprint fit is 2 despite point-in identity.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Obtain a fuller footprint: front block and IOOF Hall remain compressed to roughly half their documented 39x56 ft and 96x42 ft extents.
footprintProblem: fragment
Concave mansard replaces the hip, pedimental dormers corrected to 3 facade / 4 each side, and the 3-story rear IOOF Hall with Queen Anne east porch is now modelled; fenestration regular, no regression vs stage 3.
Silhouette/composition clearly improved but mean unchanged at 3.4, capped by fragment scale and footprint fit 2; side dormers are crowded at this compressed depth.
