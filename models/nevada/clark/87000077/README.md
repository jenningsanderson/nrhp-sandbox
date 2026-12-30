---
nrhp_ref: 87000077
name: Smith, Jay Dayton, House
state: nevada
county: clark
city: Las Vegas
address: 624 S. Sixth St.
gers_id: 8bc02082-1267-42a2-9856-af2c5bae7940
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.14501858000001
lat: 36.161004250000005
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000077
anchor:
  lon: -115.14501858000001
  lat: 36.161004250000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008fb63bb544c95cc0e53ede509d14424022f4d83b48c95cc0deff6c50a01442405202ac9f48c95cc0afdd2c149f14424040d9397249c95cc0925a28999c14424051b4bcbc4ac95cc0560e2db29d1442407a1629394cc95cc0c993ff24991442400b9b012e48c95cc0e98a08b5951442403537f0b446c95cc010cafb389a144240363a8cee45c95cc0345e5f909914424066aabb0d45c95cc07589343b9c1442408fb63bb544c95cc0e53ede509d144240
  bbox:
  - -115.1452773
  - 36.1608187
  - -115.1448186
  - 36.1611424
publishable: false
footprint_problem: merged-oversize
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000077 — Smith, Jay Dayton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Smith, Jay Dayton, House (1931, 624 S Sixth St). NPS Text + Photos 1-2 viewed: one story with basement frame dwelling 40x52 ft, low-pitched gabled + flat red-tile roof, irregular massing, central round tower with low conical red-tile roof + weather vane, asymmetrical white stucco facades, ogee-arched focal window front, round/pointed arches, wing walls, recessed covered porch/patio, carport with round-arched vehicle passage + front gable + false chimney, detached single-bay stucco garage rear (contributing, inside merged footprint, modelled as small rear block), canted bay + chimney north.

## Match decision

ACCEPT top with merged-footprint flag: score 90.0 point-in, but 748.8 m2 outline spans house+garage+carport+wing walls on three lots (documented house only 40x52 ft=193 m2); next candidate 28.6 m away fails <=25 m rule. Modelled documented house/tower/carport/garage inside merged outline; footprint fit low, anchor unverified.
Anchor = footprint ring vertex-mean (-115.14501858000001, 36.161004250000005),
never the NRHP point [-115.14493538299996, 36.16096444200008]. Footprint 748.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 7.0 m. Eave 3.8 m, tower cone/vane 7.0 m, gable ridge ~5.8 m from photos; Overture height 7.34 m consistent with tower.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): documented 40x52 ft house kept at documented size inside the merged footprint (merged-oversize flag retained, placement not inflated to the outline), red roof made less dominant (lower-pitched front gable, rear flat roof behind a tile parapet band instead of a solid red slab), ogee crown + surround on the focal arch window, tower openings, enlarged round-arched carport passage with arch face and second wing wall, canted north bay, and recessed porch posts/roof. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 87000077 Smith, Jay Dayton, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged 749 m2 footprint spans house+garage+carport+wing walls vs 40x52 ft house; ogee focal window, round tower and arched carport passage weak, red roof over-dominant.
footprintProblem: merged-oversize

## Assessment
White stucco irregular mass, tower cone, carport/garage blocks and red tile present inside merged outline.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Shrink placement to documented house, detail ogee/round arches/tower/carport, split footprint or keep merged flag.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: documented 40x52 ft house kept at documented size inside the merged footprint (merged-oversize flag retained, placement not inflated to the outline), red roof made less dominant (lower-pitched front gable, rear flat roof behind a tile parapet band instead of a solid red slab), ogee crown + surround on the focal arch window, tower openings, enlarged round-arched carport passage with arch face and second wing wall, canted north bay, and recessed porch posts/roof.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Merged 749 m2 footprint spans house+garage+carport+wing walls vs documented 40x52 ft house; red roof still dominates and ogee/tower/carport arch read weak.
footprintProblem: merged-oversize

Assessment: Documented-size placement, ogee surround, canted bay and arched carport passage present; footprint problem unchanged by stage 5.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
