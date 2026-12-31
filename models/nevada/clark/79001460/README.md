---
nrhp_ref: 79001460
name: Las Vegas Grammar School
state: nevada
county: clark
city: Las Vegas
address: 330 West Washington Avenue
gers_id: dccc8488-2b0d-4f61-8fe9-dbf1e6c7ea18
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.1463395888889
lat: 36.181344466666665
eave_height_m: 4.0
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001460
anchor:
  lon: -115.1463395888889
  lat: 36.181344466666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000008fa5b4a35dc95cc0e23554313a1742401228ac9e5dc95cc04e4ea37f38174240b202322a5fc95cc096140e73381742405872158b5fc95cc0d7d5897038174240a53d6f745fc95cc0c3b1d3b4301742407d68d59d5dc95cc03a2aedc330174240c5ef5cce5bc95cc0f36382d030174240adc497e45bc95cc00788388c381742402a42a0e95bc95cc0302fc03e3a1742408fa5b4a35dc95cc0e23554313a174240
  bbox:
  - -115.1464565
  - 36.1811739
  - -115.1462284
  - 36.181465
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001460 — Las Vegas Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Las Vegas Grammar School Branch No.1 (1922, 330 W Washington Ave). NPS Text (additional documentation, OCR garbled) + Photos viewed (side facing east, front facing south, back facing north): one-story stucco/frame Mission Revival, centrally placed curvilinear parapet denoting main entry on south front, low hipped roof, long east side with regular tall classroom windows, arched recessed panels flanking entry, chimney. Later concrete-block portions noted; modelled as 1922 block in footprint.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, 579.2 m2, margin 75.3. Footprint long axis N-S matches photo side/front relationship.
Anchor = footprint ring vertex-mean (-115.1463395888889, 36.181344466666665),
never the NRHP point [-115.14623624999996, 36.18126660400003]. Footprint 579.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.0 m, total 6.1 m. Eave 4.0 m, hip ridge 5.6 m, entry parapet ~5.65 m, chimney 6.1 m (stage-5); Overture height 6.01 m broadly consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): stage-3 disc/cylinder parapet cap removed and replaced with a stepped curvilinear Mission entry parapet with trim caps, tall regular east classroom windows with trim piers, arched panels moved to flank the entry, and a stronger chimney (total height now 6.1 m). A stage-3 defect is also fixed: the west classroom window row was duplicated overlapping on the east wall; it now sits on the west wall, so no overlapping/irregular bays remain. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 79001460 Las Vegas Grammar School

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/2.5/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Curvilinear entry parapet reads as disc/odd cap and long east classroom window rhythm is far sparser than photo; chimney weak.
footprintProblem: none

## Assessment
One-story Mission Revival stucco, low hip roof and point-in 579 m2 footprint with N-S long axis correct.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rebuild curvilinear parapet over S entry, add tall classroom windows/arch panels and chimney.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: stage-3 disc/cylinder parapet cap removed and replaced with a stepped curvilinear Mission entry parapet with trim caps, tall regular east classroom windows with trim piers, arched panels moved to flank the entry, and a stronger chimney (total height now 6.1 m). A stage-3 defect is also fixed: the west classroom window row was duplicated overlapping on the east wall; it now sits on the west wall, so no overlapping/irregular bays remain.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: East classroom window rhythm remains sparser than nomination photos and several windows read as X panels; curvilinear entry parapet is small in render.
footprintProblem: none

Assessment: Disc/cap defect removed, stepped Mission parapet, tall windows, flanking arches and chimney present; duplicated west row fixed, no overlapping bays.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
