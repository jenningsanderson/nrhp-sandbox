---
nrhp_ref: '100000549'
name: Mountain View Officers' Club
state: arizona
county: cochise
city: Ft. Huachuca
address: Kilbourn Ave.
gers_id: 2af79043-8ada-4d37-9e60-6608df37e5f2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.33666347
lat: 31.54589163
eave_height_m: 5.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000549.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000549.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000549
sculpt: sculpt.py
anchor:
  lon: -110.33666347
  lat: 31.54589163
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005f679eb78c955bc08edb792cc78b3f40eb9cb00e91955bc068a8f68ebf8b3f402e39ee948e955bc023d74d29af8b3f408b5a50ce86955bc0b709f7cabc8b3f4085c5f2f887955bc0a1aeff84c48b3f409b6e7e688b955bc00a302c7fbe8b3f405f679eb78c955bc08edb792cc78b3f40
  bbox:
  - -110.3369786
  - 31.5456415
  - -110.3363529
  - 31.5460079
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000549 — Mountain View Officers' Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

WWII Service Club SC-3 (flipped): asymmetrical T-plan, 2-story dance-hall block capped by monitor, 1.5-story side wings with clerestories, low gable roofs asphalt shingles, hipped pent sun-canopy encircling, south entry porch, two-level brick fireplace/chimney, 90x112ft, 23ft high. Text PDF Section 7 read (Photos PDF not digitized; figures in text).

## Match decision

Chosen GERS `2af79043-8ada-4d37-9e60-6608df37e5f2` v2, score 120.0, dist 0.0 m,
area 1207.1 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 120 point-in-footprint + polygon overlap 1.00, area 1207.1m2; footprint larger than documented 90x112ft (additions/merged), modelled T within footprint, merged flag.
Anchor = footprint ring vertex-mean (-110.33666347, 31.54589163), never the NRHP point
(-110.33680908355456, 31.545765521535994).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 50.7×31.2 m on footprint axes
   (u at 27.1°, offset (-1.2,-2.0) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): T-plan shrunk to documented 90x112ft (27.4x34.1m) within merged footprint; monitor clerestory windows, encircling pent canopy slabs, wing clerestory + regular windows on modelled walls. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 5.0 m / total 7.0 m from nomination form and photo proportion.
Wall [0.78, 0.7, 0.58, 1], roof [0.35, 0.33, 0.32, 1], accent [0.45, 0.3, 0.24, 1], texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 100000549 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/3/3/2 = 2.40
Verdict: HELD
Largest discrepancy: model spans c.50.6m, far beyond documented 90x112 ft (27.4x34.1m), stretching the T-plan across the merged/oversize footprint
footprintProblem: merged

## Critique
T-plan, central dance hall, side wings, monitor/clerestory suggestion, pent canopy, porch and brick chimney are recognisable from Section 7 (photos not digitized). But scale is inflated, wings read as flat slabs, encircling hipped pent canopy and 98-window rhythm are barely legible, openings are sparse slits.

## Regression/detail check
Chimney/monitor are documented, not invented; regression is scale/complexity loss—regular window/clerestory rhythm collapsed to slits.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: wings read as flat dark roof slabs and the encircling pent canopy/98-window rhythm is barely legible (text-only evidence, photos not digitized)
footprintProblem: merged

### Critique
T-plan now at documented 90x112ft within the merged footprint, with monitor clerestory, wing clerestories, pent canopy slabs, porch and brick chimney recognisable from Section 7. Openings are still sparse versus the documented window count and the model does not fill/root in the merged footprint shape, so footprint fit stays low.

### Regression/detail check
Scale reduction is documented, no unevidenced complexity; window rhythm regular where present but too sparse, chimney present, no signage/statue issue.
