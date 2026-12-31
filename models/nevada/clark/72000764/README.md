---
nrhp_ref: 72000764
name: Las Vegas Mormon Fort
state: nevada
county: clark
city: Las Vegas
address: 900 Las Vegas Blvd., N.
gers_id: 930e589b-b992-463a-b295-e219ddc1cad2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.1330871
lat: 36.1804579
eave_height_m: 3.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000764
anchor:
  lon: -115.1330871
  lat: 36.1804579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000e783aff982c85cc08993a06417174240c925e9f582c85cc0227a08991a1742408d7dc9c683c85cc07578639c1a174240aa317c9f85c85cc087b542a21a174240214bd52c86c85cc0b134f0a31a1742403ea99b3086c85cc0838eb16e17174240753bfbca83c85cc047d2246717174240e783aff982c85cc08993a06417174240
  bbox:
  - -115.1331903
  - 36.1804014
  - -115.1329932
  - 36.1805005
publishable: false
footprint_problem: reassigned-assumptive
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000764 — Las Vegas Mormon Fort

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Las Vegas Mormon Fort (1855 adobe fort, 900 Las Vegas Blvd N). NPS Text + Photos (east side, south end) viewed: fort originally 150-190 ft square, 14 ft adobe walls 2 ft thick at base tapering to 1 ft; only ~75 ft of original structure remains, protected by canopy/temporary protective roof on posts, ten later windows, three doors, museum use in part. Modelled as surviving long adobe block under flat canopy, NOT the full fort square or later visitor complex.

## Match decision

REASSIGNED assumptive: top f1cb5321 (3288 m2) is Las Vegas Natural History Museum, rejected; chosen 930e589b, 192 m2, 17.6x10.8 m, 17.4 m from NRHP point (<=25 m), long block convergent with ~75 ft surviving adobe structure. Adjacent 3a54c096 to north treated as later complex, not modelled. Duplicate: 78003379 boundary increase is same building/GERS - grouped, no second model. Anchor unverified.
Anchor = footprint ring vertex-mean (-115.1330871, 36.1804579),
never the NRHP point [-115.13325097199998, 36.18025363600003]. Footprint 191.7 m2,
dist 17.4 m, score 22.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 4.4 m. Adobe wall eave 3.6 m, canopy top 4.4 m from photos (single-story remnant under protective roof); original 14 ft walls noted, not current remnant height. Overture height 5.39 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): documented opening count completed to ten windows and three doors, battered adobe base skirt with course/lintel bands reading as wall taper, and a denser protective-canopy post row with canopy beams. Boundary-increase 78003379 remains grouped under this model with no second model; chosen-block identity vs the later complex remains unverified (reassigned-assumptive flag retained). Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 72000764 Las Vegas Mormon Fort

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Surviving adobe block under canopy reads, but ten windows/three doors, tapered adobe walls and protective-roof posts are sparse; identity of 192 m2 block vs later complex unverified. 78003379 grouped here.
footprintProblem: reassigned-assumptive

## Assessment
Long adobe remnant, flat canopy on posts and ~75 ft scale match photos; full fort square correctly not modelled.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add documented openings, adobe texture/taper, verify chosen block vs adjacent complex; keep boundary-increase grouped, no second model.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: documented opening count completed to ten windows and three doors, battered adobe base skirt with course/lintel bands reading as wall taper, and a denser protective-canopy post row with canopy beams. Boundary-increase 78003379 remains grouped under this model with no second model; chosen-block identity vs the later complex remains unverified (reassigned-assumptive flag retained).

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Chosen adobe block identity vs later complex remains unverified; ten windows/three doors and wall taper still sparse under the canopy. 78003379 grouped here.
footprintProblem: reassigned-assumptive

Assessment: Denser canopy posts/beams and battered base improve silhouette; surviving-block-only scope correct, no regression.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
