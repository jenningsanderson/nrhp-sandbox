---
nrhp_ref: 91001653
name: Leavitt, Thomas, House
state: nevada
county: clark
city: Bunkerville
address: 160 S. First West St.
gers_id: 680ee169-5f21-4428-bf81-4befcc2fa187
overture_version: 2
status: finished
held_reason: null
lon: -114.1278634
lat: 36.7708266
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001653
anchor:
  lon: -114.1278634
  lat: 36.7708266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000892fc9b72d885cc049b9a063ac624240f9b0283630885cc0e34f5436ac624240f37d271c30885cc0c229bd80a862424083fcc79d2d885cc0279309aea8624240892fc9b72d885cc049b9a063ac624240
  bbox:
  - -114.1279426
  - 36.7707673
  - -114.1277842
  - 36.7708859
publishable: true
footprint_problem: reassigned-assumptive
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001653 — Leavitt, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Leavitt, Thomas, House (1896, Bunkerville). NPS Text Section 7 + Photos 1-2 viewed: two-story brick, T plan, intersecting composition-shingle gable roof, random rubble foundation, three brick chimneys one at each gable end, inside T corners infilled two-story shed-roofed, principal (west) facade four bays: outer paired double-hung segmental-arch windows both floors, inner transom doors both floors opening to full-length wooden second-floor porch, outside stairs south, single windows other elevations. Stone granary east (contributing ancillary) not modelled as main house.

## Match decision

REASSIGNED: top 93f22dbe (77.2 m2, 10x8 m) too small for two-story T-plan brick house, treated as ancillary/granary-side footprint; chosen 680ee169, 171.0 m2, 13.6x12.5 m, 5.8 m, score 59.8, polygon-overlap 0.85, size/form convergent. Margin over top only 4.0 - flagged, anchor unverified.
Anchor = footprint ring vertex-mean (-114.1278634, 36.7708266),
never the NRHP point [-114.12772395792135, 36.770853345269884]. Footprint 171.2 m2,
dist 5.8 m, score 59.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 8.6 m. Eave 6.0 m (two stories), ridge/chimneys 8.6 m from photos; Overture height 5.24 m consistent with eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): west four-bay facade rebuilt with paired segmental-arch windows on both floors (replacing single wide arches), transom panels over the inner doors on both floors, upper-porch posts and porch roof slab over the full-length second-floor porch, stair rail at the outside stairs, rubble-foundation band, and shed roofs over the infilled T corners. Reassigned-footprint flag retained (house vs granary assignment unverified, margin 4.0). Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 91001653 Leavitt, Thomas, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Two-story T brick house and full-length upper porch read, but paired segmental windows, transom doors both floors and outside stairs simplified; reassignment margin only 4.0.
footprintProblem: reassigned-assumptive

## Assessment
Intersecting gables, three chimneys, porch balcony and 171 m2 size-convergent footprint vs too-small ancillary top candidate.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Detail west four-bay facade/porch/stairs; verify house vs granary footprint assignment.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: west four-bay facade rebuilt with paired segmental-arch windows on both floors (replacing single wide arches), transom panels over the inner doors on both floors, upper-porch posts and porch roof slab over the full-length second-floor porch, stair rail at the outside stairs, rubble-foundation band, and shed roofs over the infilled T corners. Reassigned-footprint flag retained (house vs granary assignment unverified, margin 4.0).

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: House-vs-granary footprint assignment remains unverified (margin 4.0); shed-roof infill and transom detail simplified.
footprintProblem: reassigned-assumptive

Assessment: Paired segmental-arch windows both floors, full-length upper porch, outside stair rail and rubble band read well; no regression.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
