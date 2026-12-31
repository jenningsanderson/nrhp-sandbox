---
nrhp_ref: 78000222
name: First Baptist Church of Cornish
state: new-hampshire
county: sullivan
city: Cornish Flat
address: Meriden Stage Rd. and NH 120
gers_id: a4332ae7-9a5c-4a56-9f76-b02325f976f4
overture_version: 4
status: finished
held_reason: null
lon: -72.279283583
lat: 43.4989279
eave_height_m: 7.4
total_height_m: 22.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000222
sculpt: sculpt.py
anchor:
  lon: -72.279283583
  lat: 43.4989279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000035464662dd1152c0317bd976dabf454083c9e8dbdd1152c04030478fdfbf4540bcbe2033e11152c064c4aae6debf45400a73710ae11152c0535ff12fddbf45409fd623c3e01152c03618343eddbf4540cffe9b72e01152c037c87fdcd9bf454035464662dd1152c0317bd976dabf4540
  bbox:
  - -72.2793701
  - 43.4988361
  - -72.2791372
  - 43.49901
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000222 — First Baptist Church of Cornish

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (reassigned by GPS/corner/size; ML outline overreach).

## Evidence (Section 7 read; Photos PDF viewed)

1803 two-and-half-story frame church, rectangular, cut-stone foundation, slate gable roof, decorative cornice, semicircular fan in facade gable, central nine-panel door and two flanking six-panel doors each with semicircular fan, Palladian window over center door flanked by arched windows, lozenge-decorated archivolts, tower at southeast end of roof with clock faces S/E/W, spire with scroll weathervane, white with green shutters/door trim; sides: three large stained-glass upper windows, four lower double-sash windows. Photo 1 (SE front, SW side) viewed.

## Match decision

REJECTED nearest 13ea60c8 (18.2m,139m2) and d8d3deff (33m,127m2): twin small house-sized ML rectangles west across NH 120, too small/narrow for the 2.5-story church in Photo 1. REASSIGNED to a4332ae7 (34.5m,271.4m2,h6.79): NE-corner siting at Cornish Stage Rd/NH 120 and northern end of town green, published GPS N43-29-56 W72-16-46 falls on this footprint; largest/tallest candidate. ML outline overreaches the church body (modelled 11x16m inside it), identity_held assumptive.
Chosen GERS `a4332ae7-9a5c-4a56-9f76-b02325f976f4` v4, score 5.5, dist 34.5 m, area 271.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.279283583, 43.4989279), never the NRHP point (-72.27944690899994, 43.49853685200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 8°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 7.4 m / total 19.0 m. Eave 7.4m/ridge 10.2m/spire 19m from 2.5-story form and Photo 1 proportions; Overture h6.79 is ML roof estimate, not used for tower.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.
5. Fix (stage-5, judge HELD 3.40): squat pyramid replaced with tall slender needle spire (total 19.0→22.6m, narrower belfry) with scroll weathervane; green shutters added flanking front arched windows; side rhythm unchanged/regular.

## Judge reviews

# Judge review — 78000222 First Baptist Church of Cornish
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Replace the squat pyramid with the tall slender spire seen in Photo 1 (clock stage to spire proportions are compressed).
footprintProblem: too-big

Three front doors with fans, Palladian center window flanked by arched windows, gable fan disc and clock discs on three tower faces are strong evidence matches.
Side rhythm (four lower sash, three large upper arched) is correct and regular.
Tower/spire silhouette is the main regression: pyramid cap is too wide/short against the photo's needle spire; weathervane absent.
Reassigned footprint by GPS/corner/size is defensible; ML outline overreaches the 11x16 m body modelled inside it.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Side upper windows are arched in model vs tall rectangular sash in Photo 1; ML outline overreaches body.
footprintProblem: too-big
Squat pyramid replaced by tall slender needle spire (22.6 m) with narrower belfry and scroll weathervane, matching Photo 1 silhouette.
Three fan doors, Palladian centre, clock discs, green shutters and regular 3-upper/4-lower side rhythm retained without regression.
Improvement from prior mean 3.40.
