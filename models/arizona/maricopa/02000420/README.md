---
nrhp_ref: '02000420'
name: Palmer, E. Payne, House
state: arizona
county: maricopa
city: Phoenix
address: 6012 N. Central Ave.
gers_id: d2977a9b-1cb9-4b45-95fb-373eb596b860
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07491757
lat: 33.52488211
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000420
sculpt: sculpt.py
anchor:
  lon: -112.07491757
  lat: 33.52488211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ce908543ca045cc02fde8fdb2fc3404046c71f56c9045cc06e5f515b34c340401b84b9ddcb045cc0fce5eece35c340409d2e8b89cd045cc0cbf044b52dc340406749db53cd045cc048403b962dc340404f9143c4cd045cc0f68fcf752bc34040693ba6eeca045cc0975fbcd529c3404051723dc0c9045cc0dc8310902fc34040ce908543ca045cc02fde8fdb2fc34040
  bbox:
  - -112.075059
  - 33.5247142
  - -112.0747886
  - 33.5250796
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000420 — Palmer, E. Payne, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1925 two-storey Period Revival/Cape Cod-Colonial, rectangular plan, steep clipped-gable wood-shingle roof, shed dormers front/rear, symmetrical east facade, central Georgian pediment entry, French doors, shutters, one rear chimney. Photo 1 east facade viewed.

## Match decision

Chosen GERS `d2977a9b-1cb9-4b45-95fb-373eb596b860` v2, score 11.9, dist 28.1 m,
area 606.3 m², margin vs next listed candidate -20.8.
small east candidates across Central rejected; 606m2 NW merged house/carriage/garage footprint dist28m, main block shrunk/offset SE toward point; identity_held merged reassignment.
Anchor = footprint ring vertex-mean (-112.07491757, 33.52488211), never the NRHP point
(-112.07486229699998, 33.52446039900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): clipped-gable roof (gable walls to clipped top edge, roof clip planes to ridge) replacing plain gable; stepped Georgian pediment + stouter entry columns; flat dormer/opening panels. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 4.8 m / total 8.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.9, 0.86, 0.78, 1], roof [0.4, 0.32, 0.26, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 02000420 Palmer, E. Payne, House

Scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: merged house/carriage/garage footprint reassigned and shrunk/offset; clipped gable modelled as plain gable
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Two-storey rectangular block, steep roof, three shed dormers front and rear, symmetrical east facade with central entry, French-door rhythm, shutters and one rear chimney match photo/text. Georgian pediment is only a thin floating slab; openings bowtie. Palette from sculpt.py/README: pale walls, brown wood-shingle roof, dark glass.

Regression/detail: dormers/chimney documented, shutters are roof-material slabs not accent-black, entry slab attached but weak, no unevidenced signage, no roofless range. Footprint 2 (<3): 606.3 m2 merged footprint at 28.1 m, score 11.9, block shrunk/offset SE, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: merged house/carriage/garage footprint reassigned/shrunk; clipped-gable roof fans into a spiderweb in front view (regression)
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Flat dormer/opening panels, stepped Georgian pediment and stouter entry columns improve the facade, and opposite view shows clipped ends, but front roof clip planes fan to a point over the dormers, a clear regression vs stage-3's clean plain gable. Palette: pale walls, brown wood-shingle roof, dark glass. Regression/detail: dormers/chimney/shutters documented, no signage; roof complexity added without a clean silhouette, and merged identity cap unchanged at footprint 2.
