---
nrhp_ref: 93000688
name: Parish House
state: nevada
county: storey
city: Virginia City
address: 109 S. F St.
gers_id: ebd0dba5-506b-4791-9d6a-c3a71e21008d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; ML footprint 60.2m2 undersized vs documented ~1000 sq ft floors;
  modelled larger on footprint axes
lon: -119.64787005
lat: 39.3089649
eave_height_m: 7.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000688
sculpt: sculpt.py
anchor:
  lon: -119.64787005
  lat: 39.3089649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005e6919a977e95dc0ee6cd96b8ba74340e1c336f375e95dc0062571fb8aa743400bfec8be75e95dc0b8af03e78ca7434087a3ab7477e95dc0a0f76b578da743405e6919a977e95dc0ee6cd96b8ba74340
  bbox:
  - -119.6479285
  - 39.3089289
  - -119.6478116
  - 39.3090009
publishable: false
footprint_problem: too-small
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
    iteration continues; ML footprint 60.2m2 undersized vs documented ~1000 sq ft
    floors; modelled larger on footprint axes
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000688 — Parish House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: undersized ML footprint vs nomination dimensions; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1876 Italianate two floors over full basement, facing west SE corner S F/Taylor, redwood tongue-groove walls paint near original, gentle-slope roof to center rectangular flat top rise ~6ft, scroll brackets under eaves, porch scrolled brackets decorative panels, arched windows floral molding ~3x7ft two glass sections, bay windows column moldings (photo: two-story front bay), ceilings 11ft/10ft, floors ~1000sqft each, length 38ft, red brick chimney east rear flat roof, 1982 south addition+garage NOT modelled as historic mass. Photo 1 viewed looking east.

## Match decision

Chosen GERS `ebd0dba5-506b-4791-9d6a-c3a71e21008d` v1, score 36.6, dist 3.4 m,
area 60.2 m², sources Microsoft ML Buildings. score36.6 dist3.4m margin10.9 chosen ebd0dba5 ML 60.2m2 6.6x9.1m; undersized vs text 38ft/1000sqft floor, model 8x11.6m on footprint axes, footprint fit low. Rejected 191m2 west neighbour (includes other/addition mass).
Anchor = footprint ring vertex-mean (-119.64787005, 39.3089649), never the NRHP point
(-119.64778186099994, 39.30900709000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.0×11.6 m block on footprint axes
   (u at 80.6°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.4 m / total 9.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): rematch re-checked — 90.1 m2 11.6x7.7 m candidate at 20.7 m matches the 38 ft/~1000 sq ft text but has no name/address evidence vs chosen ML fragment at 3.4 m, so GERS kept and fragment documented; model shrunk 8x11.6 m -> 7.2x10.6 m total with bay/porch inside the front line, bay rebuilt three-sided (front + angled faces, both floors), paired front window above entry, full basement expressed with band and basement windows. Regression vs stage 3: side arched windows remain evenly spaced (4 per floor), flat-top hip/rear chimney silhouette retained, no dormers invented.

## Judge reviews

# Judge review — 93000688 Parish House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Chosen ML footprint is 60.2 m2 (6.6x9.1 m) but the model is 8x11.6 m plus bay/porch, matching the nomination's 38 ft / ~1000 sq ft floors rather than the footprint it is rooted to.
footprintProblem: too-small

## Assessment
Two floors, gentle hip to flat center, two-story front bay, porch, arched windows and white tongue-and-groove walls read against Photo 1, but bay has two windows per floor instead of a three-sided bay, front paired window is single, and full basement is not expressed.

## Regression / detail checks
Window regularity: side arched windows evenly spaced (4 per floor). Silhouette: flat-top hip and rear brick chimney present; eave overhang/brackets simplified, no dormers invented.

## Fix instructions
Rematch to a footprint consistent with 38 ft length (or document ML fragment), model three-sided bay, paired front window and basement level.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Chosen ML footprint is 60.2 m2 (6.6x9.1 m) but the shrunk model is still 7.2x10.6 m, between the fragment and the nomination's 38 ft / ~1000 sq ft floors; the centre flat roof also reads as an overhanging slab above the hip rather than the inset flat top in Photo 1.
footprintProblem: too-small

Assessment: Two floors over expressed full basement, gentle hip to centre flat, three-sided two-story front bay (front + angled faces, both floors), paired front window above entry porch, regular arched side windows (4 per floor) with basement windows, bracketed eaves/porch and white tongue-and-groove walls match Section 7/Photo 1. Chimney is wall-coloured rather than red brick and window accent is taupe rather than dark glass; floral/column moldings are simplified away.
Regression/detail check vs stage-3: side arched windows remain evenly spaced and regular, flat-top hip/rear chimney silhouette retained, no dormers invented; bay/paired-window/basement additions are documented, flat-roof slab noted above is the one over-complication.
