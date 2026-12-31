---
nrhp_ref: 03000903
name: El Paso and Southwestern Railroad Depot
state: arizona
county: pima
city: Tucson
address: 419 W. Congress St.
gers_id: 9abdcd68-0c8f-4315-85a5-307f442d6777
overture_version: 2
status: held
held_reason: 'identity_held: score 33.2 below 34, assumptive nearest-footprint match'
lon: -110.97842159
lat: 32.23127821
eave_height_m: 6.2
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000903
sculpt: sculpt.py
anchor:
  lon: -110.97842159
  lat: 32.23127821
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000168733bf9abe5bc078f2446ba01d4040cbd35ee9a1be5bc00d840948a01d4040b9967fe3a1be5bc05023e3079d1d404096671481a0be5bc0f71f990e9d1d40404f8aa07ba0be5bc040f273e8991d4040266d4f359fbe5bc0522f53ee991d4040de8fdb2f9fbe5bc06b4f7fac961d40405c5837de9dbe5bc0124c35b3961d4040147bc3d89dbe5bc0a3128da4931d4040f81164a99abe5bc0ae4a7db4931d4040168733bf9abe5bc078f2446ba01d4040
  bbox:
  - -110.9786323
  - 32.2310682
  - -110.9781898
  - 32.2314581
publishable: false
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: score 33.2 below 34, assumptive nearest-footprint match'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000903 — El Paso and Southwestern Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Neo-Classical Revival depot, buff brick with terra-cotta entablature/trim, central terminal pitched roof in red Mexican channel tile, flat portico roofs, main entries flanked by four large Indiana limestone columns, smaller columns around portico, two-story arcuated openings with terra-cotta trim, skylight drum. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `9abdcd68-0c8f-4315-85a5-307f442d6777` v2, score 33.2, dist 6.8 m,
area 1277.9 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 33.2, dist 6.8m, area 1277.9m2; nearest <=25m assumptive match on Congress St, margin over 292.2m2 neighbour. identity_held: score below 34, assumptive nearest-footprint match; footprint bbox 42x43m includes porticos/platform, modelled terminal+porticos shrunk centred.
Anchor = footprint ring vertex-mean (-110.97842159, 32.23127821), never the NRHP point
(-110.97814701399994, 32.23150416800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 30×18 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.78, 0.66, 0.48, 1], roof [0.62, 0.26, 0.16, 1], accent [0.9, 0.86, 0.76, 1], texture brick —
chosen to read as documented material, not generic tan. Heights eave 6.2 m /
total 9.2 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 2/3/3/4/3=3.00 HELD): rebuilt as the documented low horizontal depot -- modest pitched red-tile roof over the central terminal only (ridge 8.1 m, total 8.5 m with low skylight drum), flat pale composition portico roofs at either end on rows of smaller columns with entablature bands and recessed dark glass walls; four large limestone (trim) columns flank each central entry under a shallow porch slab. Accent is now dark glass (was cream, rendering windows pale). Regression vs stage 3: arcuated opening rhythm/symmetry kept, barn-like full-length gable and front/back portico slabs removed; no chimney/dormers. Palette wall buff brick [0.78,0.66,0.48], roof red tile (central only) [0.62,0.26,0.16], accent dark glass [0.15,0.19,0.21], trim limestone/composition.

## Judge reviews

# Judge review — 03000903 El Paso and Southwestern Railroad Depot (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: a large pitched gable roof dominates the model, whereas the nomination photos show a low, horizontal depot with flat portico roofs and only a modest raised central terminal roof.
footprintProblem: too-big

Critique: Buff brick, red tile, limestone/terra-cotta trim palette is apt and arcuated openings, portico columns and skylight drum are attempted. Massing is the failure: the gable makes it read as a barn/warehouse, porticos are thin slabs on sparse columns rather than the documented columned entries, and the drum pokes oddly through the roof. Footprint bbox 42x43 m includes porticos/platform; modelled terminal shrunk centred, assumptive nearest match (score 33.2) identity_held.

Regression/detail check: Opening rhythm is regular and symmetrical; detail check: no invented chimney/dormers, but skylight drum silhouette is wrong in scale/placement and entablature is a plain band.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: portico recessed walls read as solid near-black glass slabs and arcuated openings remain shard-like, so entries are darker/heavier than the documented columned porticos
footprintProblem: too-big

Critique: Stage-5 fix verified: barn-like full gable gone; modest red-tile pitched roof over central terminal only, flat pale portico roofs at both ends on column rows with entablature bands, four limestone columns at central entries, low skylight drum. Buff brick/red tile/limestone palette apt. Footprint includes porticos/platform and match is assumptive nearest (identity_held), capping footprint at 3.

Regression/detail check: Regression vs stage 3: symmetrical arcuated rhythm kept, oversize gable and front/back slabs removed; detail check: no invented chimney/dormers, drum now subordinate, entablature still a plain band.
