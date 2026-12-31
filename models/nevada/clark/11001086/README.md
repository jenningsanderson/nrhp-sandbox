---
nrhp_ref: 11001086
name: Morelli House
state: nevada
county: clark
city: Las Vegas
address: 861 E. Bridger Ave.
gers_id: 7da751d6-945b-4612-863d-e6d709cfad5b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.13869734999999
lat: 36.16713276666667
eave_height_m: 3.3
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11001086
anchor:
  lon: -115.13869734999999
  lat: 36.16713276666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000046be6dae1c85cc0f183f3a963154240647f8fb0dec85cc0a44808a0621542408e740646dec85cc08423edeb65154240f8f076cee0c85cc03139ffc06615424093286a1fe1c85cc01abbe93b6415424092f7bbc1e1c85cc0bbe0c27064154240046be6dae1c85cc0f183f3a963154240
  bbox:
  - -115.1387851
  - 36.1670723
  - -115.1385665
  - 36.1671983
publishable: false
footprint_problem: reassigned-assumptive
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11001086 — Morelli House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Morelli House (1959, relocated 2001 to 861 E Bridger Ave). NPS Text Section 7 read; Photos PDF not digitized (placeholder), text-only label. Essentially rectangular, long and low, flat roof with crushed white rock, widely overhanging eaves on exposed redwood beams, pale gray stucco + painted redwood vertical battens, decorative open-work cement block screens with clerestory/gallery above on front, rear floor-to-ceiling glass bank + sliding door, small master-bedroom ell, redwood double entry doors (robin's-egg blue), concrete patio rear.

## Match decision

REASSIGNED assumptive: top 2cdf24be (2733 m2, named 'eat.') and 8865ca67 (Bargain Motel) rejected as neighbouring commercial blocks; chosen 7da751d6, 171 m2, 17.8x11.4 m, 24.0 m from NRHP point (<=25 m), size/form convergent with long low rectangular house. Anchor unverified.
Anchor = footprint ring vertex-mean (-115.13869734999999, 36.16713276666667),
never the NRHP point [-115.13877064399998, 36.16688131300003]. Footprint 171.2 m2,
dist 24.0 m, score 16.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.3 m, total 3.9 m. Eave 3.3 m, flat roof/parapet 3.9 m (one story, gallery clerestory); Overture height 4.38 m broadly consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): projecting cement open-work screen panels with regular lattice, clerestory mullions/gallery band, vertical redwood battens, exposed beam ends front and rear, leaded-glass panel above the enlarged double entry doors, and a floor-to-ceiling rear glass bank with mullions. Palette note: the four-material model palette keeps accent as redwood (battens/beams/screens); the doors' robin's-egg blue paint is documented here but not separately colourable in that palette. Text-only label and reassigned-footprint flag retained. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 11001086 Morelli House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/2.5/2.5/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Text-only: decorative open-work block screens, clerestory/gallery, redwood battens/beams and blue double doors barely read; rear glass bank absent in render view.
footprintProblem: reassigned-assumptive

## Assessment
Long low flat-roof rectangle, overhanging eaves and 171 m2 reassigned footprint size-convergent; anchor unverified.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add front screens/clerestory, exposed beams/battens, blue doors and rear glass; verify reassigned footprint identity.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: projecting cement open-work screen panels with regular lattice, clerestory mullions/gallery band, vertical redwood battens, exposed beam ends front and rear, leaded-glass panel above the enlarged double entry doors, and a floor-to-ceiling rear glass bank with mullions. Palette note: the four-material model palette keeps accent as redwood (battens/beams/screens); the doors' robin's-egg blue paint is documented here but not separately colourable in that palette. Text-only label and reassigned-footprint flag retained.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Text-only (Photos placeholder): open-work screens/battens now read, but robin's-egg blue double doors are not colourable in the palette and rear glass bank/clerestory remain weak in render; reassigned footprint unverified.
footprintProblem: reassigned-assumptive

Assessment: Long low flat-roof mass and overhang correct; openings regular, no regression vs stage 3.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
