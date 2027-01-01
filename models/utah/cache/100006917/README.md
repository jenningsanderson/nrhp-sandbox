---
nrhp_ref: 100006917
name: Watterson, William, Jr., and Caroline, House
state: utah
county: cache
city: Logan
address: 449 West 100 North
gers_id: e612b3df-9a8e-4da7-8c31-f37860087ad4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.846503475
lat: 41.733822175
eave_height_m: 4.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006917
  shpo_nomination: http://history.utah.gov/wp-content/uploads/2021/07/PRES-UT_Cache-County_William-and-Caroline-Watterson-House.pdf
anchor:
  lon: -111.846503475
  lat: 41.733822175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f2686892bf65bc0c79459ceefdd4440a7cf0eb82ef65bc0501c40bfefdd4440a1b316b02ef65bc0647f34f7ebdd4440e469f9812bf65bc046387705ecdd44401f2686892bf65bc0c79459ceefdd4440
  bbox:
  - -111.8466015
  - 41.7337636
  - -111.8464055
  - 41.7338808
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006917 — Watterson, William, Jr., and Caroline, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1886/1889 1.5-story Victorian Eclectic/Eastlake double cross-wing H-plan red brick (now painted blue-grey) rubblestone foundation, parallel semi-octagonal gable-end wings south connected by hyphen, recessed shed-roof central front porch Tuscan columns, high-pitched roof gable ends front+rear both wings, pent roofs over bay windows, fish-scale shingle gable ends bargeboard ornament, three chimneys, rear shed addition. NPS Text/Photos undigitized (PNG placeholders, nomination coords erroneous); Utah SHPO nomination PDF text+photos used, inference labelled.

## Match decision

No candidates: NRHP point (41.440152,-111.504724) is erroneous, ~45 km SE. Reassigned by address: geocode 449 W 100 N (41.7338,-111.84648) inside Overture footprint e612b3df (206 m2, 16.5x14.3 m, parcel width 52.16 ft convergence). Identity held (no candidate score).
Anchor = footprint ring vertex-mean (-111.846503475, 41.733822175),
never the NRHP point [-111.50472399999995, 41.44015200000007]. Footprint 206.0 m2,
dist None m, score None, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 8.0 m. 1.5-story, 10'10 ceilings; eave 4.4/ridge 8.0 from SHPO photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Pent (low cone) roofs with trim bands over both bays, fish-scale gable discs and bargeboard brackets, recessed hyphen porch columns thickened to Tuscan with capitals/entablature; H-plan/blue-grey kept.

Could not fix: Identity still held: NPS point erroneous, address-geocode reassignment not conclusively proven by cache.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [15.7, 8.6, 14.7] m, ymax 8.6 m,
1404 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 100006917 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: SHPO text/photos in cache (NPS undigitized); identity-held — HELD despite form match. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity held: NPS point erroneous (~45 km SE), reassigned by address geocode; H-plan double cross-wing form and blue-grey paint match SHPO photos, but cache does not conclusively prove this footprint is 449 W 100 N (nearby candidates in cache).
footprintProblem: unsure-match
Fix instructions: Verify parcel/address-to-footprint identity independently; model itself needs pent roofs over bays, fish-scale gable/bargeboard detail, recessed hyphen porch on Tuscan columns.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 238 -> stage2 670 -> stage3 866 (monotonic detail add, no stage-4 geometry change by judge). Bbox [15.7, 8.6, 14.4] m (x/y/z), ymax 8.6 m. Palette wall/roof/trim/accent = [[0.62, 0.7, 0.72], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity held: NPS point erroneous and address-geocode reassignment is not conclusively proven by cache, despite SHPO photos.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 866 -> stage5 1404; bbox [15.7, 8.6, 14.7] m (x/y/z), ymax 8.6 m; palette [[0.62, 0.7, 0.72], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: H-plan double cross-wing, blue-grey paint, pent bay roofs, fish-scale gables and recessed hyphen porch match SHPO photos, but identity-held stays HELD.
