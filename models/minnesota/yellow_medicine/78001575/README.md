---
nrhp_ref: '78001575'
name: Lund, John G., House
state: minnesota
county: yellow_medicine
city: Canby
address: 101 W. 4th St.
gers_id: 14935bee-2532-4011-885a-3f4b7759a2fe
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.272863
lat: 44.71160925
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001575
sculpt: sculpt.py
anchor:
  lon: -96.272863
  lat: 44.71160925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be66b96c741158c0e23ac615175b4640707b82c4761158c06aa2cf47195b46402d3e05c0781158c02b4f20ec145b46407c293c68761158c073637ac2125b4640be66b96c741158c0e23ac615175b4640
  bbox:
  - -96.272995
  - 44.71151
  - -96.272731
  - 44.711709
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3a7b7c8e-76aa-44ba-a64b-f5df94ceb460
  judge_agent: b07b229b-cf9f-406c-9d57-f13fcc00b429
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001575 — Lund, John G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1891 wood-frame clapboard vernacular house (28x24ft SE section) transformed 1900 into Queen Anne: asymmetrical composition, two-story tower with recessed porch, multi-gabled roof (seven gables per museum), encircling porches, ball-and-stick portieres/balustrades on second-story porches, stained-glass windows/transoms, turned posts/spindlework/gingerbread. Carriage barn west (separate). NPS Section 7 read; Photos south+east facades and barn viewed.

## Match decision

Chosen GERS `14935bee-2532-4011-885a-3f4b7759a2fe` v4, score 36.2, dist 3.8 m,
area 237.9 m², sources Microsoft ML Buildings. Score 36.2, dist 3.8m, 237.9m2 ML rectangle 17.5x13.5m, margin 27.4 over next; size fits enlarged Queen Anne + porches. Front taken as SE long side (-v).
Anchor = footprint ring vertex-mean (-96.27286300, 44.71160925), never the NRHP point
(-96.27271547699996, 44.71159706600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 56.7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as documented; lettering not modelled.

Asymmetrical multi-gable massing on footprint rectangle, corner tower with steep pyramid roof+finial, encircling 2-tier porches/balconies, decorative gable truss bands. Colour warm cream/red-brown trim inferred (B/W evidence). Heights eave 6.6 m / total 10.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (MN SHPO PDF for Coin School) were sufficient.

## Judge reviews

# Judge review — 78001575 Lund, John G., House

Independent judge (separate from sculptor), stage-3 candidate render compared with nomination Section 7/photos in cache-mn8. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2.0/2.0/2.0/2.0/3.0 = 2.20
Verdict: HELD
Largest discrepancy: Seven-gable Queen Anne composition with two-storey encircling porches/balustrades is reduced to a plain box under two large roof masses and a single-storey porch slab.
footprintProblem: none

Evidence: 1891 house transformed 1900, asymmetrical Queen Anne, two-storey tower with recessed porch, multi-gabled roof (seven gables), encircling porches, ball-and-stick balustrades, stained glass, turned posts/spindlework/gingerbread; south/east photo shows stacked porches and multiple front gables (barn photo is a separate building, correctly not modelled).
Massing/roof: tower cone present but front gables/dormer gables and asymmetrical breaks are missing; roof reads as oversized hip/cone masses.
Openings/bays: uniform brown window slabs, no stained-glass/transom differentiation, bay rhythm far simpler than photo.
Features: only one porch tier with thin posts; second-storey porch, balustrades, spindlework and recessed tower porch absent; gingerbread is a flat band.
Materials/colour: cream/red-brown is inference from B/W evidence and reads muddy; trim should be lighter/more contrasted if documented elsewhere, otherwise flag.
Footprint fit: 237.9 m2 ML rectangle, score 36.2 at 3.8 m, size fits house+porches; rectangle cannot verify tower/porch plan.
Regression/detail check: windows are regular but monotonous, not the documented varied Queen Anne openings; finial present, chimney present, no dormer detail. Add front gables and second porch tier before ornament.
