---
nrhp_ref: 09000960
name: Gist Residence
state: arizona
county: pima
city: Tucson
address: 5626 E. Burns St.
gers_id: 72fea9e5-30db-4930-9aef-b5eb438f72eb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.87298264
lat: 32.22588021
eave_height_m: 3.7
total_height_m: 3.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000960
sculpt: sculpt.py
anchor:
  lon: -110.87298264
  lat: 32.22588021
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aa2281abe1b75bc0485e8c37e81c40408356bb81ddb75bc04e918d51e81c4040acd56883ddb75bc0dc31d010e91c404089d40f45dcb75bc0acad3319e91c4040c5909c4cdcb75bc0284dde5bec1c404045fe4fb4e1b75bc0529e7939ec1c4040aa2281abe1b75bc0485e8c37e81c4040
  bbox:
  - -110.8731509
  - 32.2258367
  - -110.8728192
  - 32.2259631
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000960 — Gist Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1958 Gist Residence: rectangular plan 68x60ft, burnt-adobe walls on battered exposed-aggregate concrete stemwall raised 4ft, low roof with 1ft eave, screened patios with expressed 2x12 wood post/beam structure at 6ft centres on north elevation, 160 linear ft floor-to-ceiling glass north/south, French doors to screened courtyards, original garage SW. Section 7 read; Photos PDF not digitized (1.9KB stub), text-only.

## Match decision

Chosen GERS `72fea9e5-30db-4930-9aef-b5eb438f72eb` v2, score 38.4, dist 1.6 m,
area 402.2 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 38.4, dist 1.6m, area 402.2m2, bbox 31x14m (includes garage expansion); modelled documented 68ft house shrunk to 21x15m centred in footprint.
Anchor = footprint ring vertex-mean (-110.87298264, 32.22588021), never the NRHP point
(-110.87286476499997, 32.225848307000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 21×15 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.66, 0.42, 0.3, 1], roof [0.4, 0.34, 0.28, 1], accent [0.3, 0.42, 0.46, 1], texture brick —
chosen to read as documented material, not generic tan. Heights eave 3.6 m /
total 4.1 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/4/3/3/3=3.20 HELD): screened patios now on both north and south -- expressed posts at 6 ft centres, dark screen panels between posts, mid-rails, beams and patio floors under the extended thin pale roof; battered stemwall as three shrinking layers raising the house (glass now floor-to-ceiling from stemwall top); centre bays are French doors; original SW garage added as a subordinate flat-roofed block joined by a courtyard wall. Accent darkened to dark glass/screen. Regression vs stage 3: nine-bay glass rhythm and low rectangular massing kept; screens read solid-dark at this scale (mesh not modelled). Palette wall burnt adobe, roof pale gravel, accent dark glass/screen, trim aggregate/wood structure.

## Judge reviews

# Judge review — 09000960 Gist Residence (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: screened-patio expressed post/beam structure appears on one side only with no screens, and the battered raised stemwall and original SW garage are missing.
footprintProblem: too-big

Critique: Text-only evidence. Rectangular low block with nine floor-to-ceiling glass bays north/south, flat roof with eave overhang, stemwall band and patio posts at roughly documented centres captures the glass-house idea. Burnt-adobe palette is apt; roof slab is heavy. Footprint bbox includes garage expansion; documented 68x60 ft house modelled shrunk centred, identity strong (dist 1.6 m).

Regression/detail check: Glass bay rhythm is regular and aligned; detail check: French doors to courtyards not distinguished, no invented chimney/dormers, screens absent.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: screened patios read as solid dark walls under a fragmented roof plane, so the expressed post/beam-and-screen character and floor-to-ceiling glass house read are muddied
footprintProblem: too-big

Critique: Stage-5 fix verified (text-only evidence): screened patios on both north and south with posts at documented centres, screen panels, rails/beams/floors; battered stemwall in three layers raising the house, centre French doors, original SW garage as subordinate block with courtyard wall. Nine-bay glass rhythm kept, but screens are solid-dark (mesh not modelled) and roof/patio junction looks broken in render. Footprint includes garage expansion, documented house shrunk centred, footprint capped at 3.

Regression/detail check: Regression vs stage 3: low rectangular massing and glass rhythm kept, one-sided patio corrected; detail check: French doors present, no invented chimney/dormers, screen mesh absent.
