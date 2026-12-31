---
nrhp_ref: '90001526'
name: Men's Gymnasium, University of Arizona
state: arizona
county: pima
city: Tucson
address: E. Fourth St., University of Arizona campus
gers_id: 151c3951-4619-4672-a879-b17aa13c588a
overture_version: 4
status: finished
held_reason: null
lon: -110.95010422
lat: 32.23115113
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001526
sculpt: sculpt.py
anchor:
  lon: -110.95010422
  lat: 32.23115113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f00000018f9abb6d1bc5bc0ded15a2ca01d40401de4f560d2bc5bc0b452ad2aa01d4040f464485fd2bc5bc0cdb458e59d1d4040241a93b4d1bc5bc062742fe69d1d4040b8d969b5d1bc5bc00ca36a05971d4040b8d969b5d1bc5bc084d90418961d40408f5abcb3d1bc5bc04e0efa2d951d4040354069a8d1bc5bc058a192848e1d40406be0fda7d1bc5bc0ab43c93f8e1d4040dcc6551bd2bc5bc01684f23e8e1d4040ee314745d2bc5bc01684f23e8e1d4040c4b29943d2bc5bc02f14b01d8c1d4040416150a6d1bc5bc059935d1f8c1d4040014ae8d3cfbc5bc041518f238c1d4040aa6f4f46cbbc5bc0d00b772e8c1d4040457cccaccabc5bc065cb4d2f8c1d40406ffb79aecabc5bc0a53eda498e1d4040d4eefc47cbbc5bc0117f03498e1d4040330e3f49cbbc5bc0ec2c1fee8f1d4040c8cd154acbbc5bc01bc528be901d404027ed574bcbbc5bc0af7ec74b921d40408c289254cbbc5bc0f12e17f19d1d4040b0bcf5abcabc5bc01aaec4f29d1d4040457cccaccabc5bc0c795c4a39e1d40400fdc37adcabc5bc097c9703c9f1d4040a49b0eaecabc5bc07ec9213da01d40408007ab56cbbc5bc0554a743ba01d404055682096cdbc5bc0ae4dbe34a01d4040d82c978dcebc5bc0f00e3a32a01d4040b4983336cfbc5bc05b4f6331a01d404018f9abb6d1bc5bc0ded15a2ca01d4040
  bbox:
  - -110.9503405
  - 32.2308385
  - -110.9498701
  - 32.2314526
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001526 — Men's Gymnasium, University of Arizona

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1926 Bear Down Gymnasium, two-story red brick Classical Revival, 120x232ft (front 143ft), segmental arched/vaulted roof behind curved north/south parapets, shoulder stair masses, 7ft concrete podium, 17ft-wide recessed entrance arch rising 24ft with cast-concrete surround and wide steps, grouped multi-pane steel windows in two tiers, corbeled entablature with diamond metopes, GYMNASIUM panel in parapet curve (blank panel modelled).

## Match decision

score 90.0 point-in-footprint area 2590.5m2 named Bear Down Gymnasium; bbox 44x68m matches documented front/depth. Chosen GERS `151c3951-4619-4672-a879-b17aa13c588a` v4, score 90.0, dist 0.0 m,
area 2590.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.95010422, 32.23115113), never the NRHP point (-110.95002035099998, 32.231044980000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.6×67 m modelled block on footprint axes
   (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3/2.5/4/4.5): curved north/south parapets rebuilt as fine panelized arcs (61 panels, smooth curve not stepped mission panels); entrance arch at full documented 17x24 ft on a proud plane with cast-concrete pilasters, legible; GYMNASIUM panel proud of parapet. Regression vs stage-3: podium, vault, two-tier window rhythm, bands unchanged.

Palette wall [0.55, 0.27, 0.2, 1] / roof [0.42, 0.42, 0.4, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture brick.
Heights eave 11.0 m / total 14.6 m — Eave 11.0m/total 14.6m: podium + two tiers + vault, documented arch 7.3m, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 90001526 Men's Gymnasium, University of Arizona

Scores: 3.5/3/2.5/4/4.5 = 3.50
Verdict: HELD
Largest discrepancy: sweeping curved north/south parapets are stepped mission panels and the 17x24 ft entrance arch is undersized/obscured, so the defining facade curve is illegible
footprintProblem: none

## Critique
Named point-in footprint at documented size, podium, shoulder stair masses, segmental vault strips, two-tier grouped windows, bands and blank GYMNASIUM panel are present; red brick/grey roof palette in sculpt.py. But Section 7/photo identity is the smooth 138 ft-radius curved parapet and cast-concrete entrance arch — model parapet is 13 stepped boxes per side and the arch reads small behind the vault/podium in render. Features 2.5.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: window tiers regular; bowties painter-sort, scored from sculpt.py. Curved parapet must not be stepped panels; no unevidenced chimney/dormer; lettering correctly blank. Vault strips stepped but acceptable massing.

## Re-judge (stage-5 candidate, independent)

Final scores: 4/3.5/4/4/4.5 = 4.00
Verdict: PASS
Largest discrepancy: entrance arch is proud of the wall rather than recessed, and the segmental vault still reads as stepped strips
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Curved north/south parapets are now fine panelized arcs (61 panels) reading as the smooth sweeping curve in the photo, and the entrance arch is at full documented 17x24 ft (5.2x7.3 m in sculpt.py) with cast-concrete pilasters and blank GYMNASIUM panel proud of the parapet. Podium, shoulder stair masses, two-tier grouped windows, bands and red brick/grey palette match Section 7; named point-in footprint at documented size.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3 stepped mission panels, parapet curve and arch legibility are clear improvements; window tiers regular, bowties painter-sort. No unevidenced chimney/dormer; lettering correctly blank.
