---
nrhp_ref: 92000121
name: Goodsprings Schoolhouse
state: nevada
county: clark
city: Goodsprings
address: San Pedro Ave. E of jct. with Esmeralda St.
gers_id: 83383be0-c194-4ea7-bf68-cca3cdc44411
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.43560244
lat: 35.83154612
eave_height_m: 4.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000121
  substitute_source_1: https://npgallery.nps.gov/AssetDetail/NRIS/92000121
  substitute_source_2: https://en.wikipedia.org/wiki/Goodsprings_Schoolhouse
anchor:
  lon: -115.43560244
  lat: 35.83154612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008e2c4fd6dedb5cc0c7c5072c6fea41401c29b6dddfdb5cc097416b346fea414005d0decfdfdb5cc0a10b8fa273ea41407a11120ee2db5cc06b8203b573ea414057ae5c14e2db5cc06dfe04bc71ea41407b2bb759e1db5cc05bc125b671ea41408147af61e1db5cc0df07d6276fea4140daa38169e2db5cc0af8339306fea414015600e71e2db5cc05772bad16cea4140944847dededb5cc0fe405eb46cea41408e2c4fd6dedb5cc0c7c5072c6fea4140
  bbox:
  - -115.4356959
  - 35.8314424
  - -115.4354759
  - 35.8316561
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000121 — Goodsprings Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Goodsprings Schoolhouse (1913, Colonial Revival, San Pedro Ave). NPS Text/Photos PDFs not digitized ('not yet been digitized' placeholder); substitute sources: NPS asset record (Colonial Revival, Price, 1913/1916/1934) + published photo description (single-story red-brick, gabled shingled roof, white-trimmed windows, two covered entrances, distinctive bell tower/spire) - URLs in README; Mapillary panorama search no coverage within 300 m. Bay rhythm inferred from footprint 19.7x23.3 m, labelled inference. NOT NPS-photo-reviewed.

## Match decision

ACCEPT top: score 38.7 (>=34), 1.3 m, 314.9 m2, margin 20.3 over next.
Anchor = footprint ring vertex-mean (-115.43560244, 35.83154612),
never the NRHP point [-115.43564390999995, 35.83156502500003]. Footprint 314.9 m2,
dist 1.3 m, score 38.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.0 m, total 8.6 m. Eave 4.0 m, gable ridge 6.2 m, bell tower/spire 8.6 m (stage-5; substitute photo); Overture height 3.44 m consistent with eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): bell tower made taller and narrower with a steeper spire (total height now 8.6 m), belfry arch openings on front and side, tower string course/cornice and white corner trim, both entrances covered (posts + gablet/beam), gabled shingled roof retained with a gable window, and white window heads/sills with dark glass (accent palette corrected from white to dark so windows read as glass, white trim carried by the trim material). Substitute-source/inferred bay rhythm retained; NOT NPS-photo-reviewed. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 92000121 Goodsprings Schoolhouse

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/3/2.5/3.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Substitute-source: bell tower/spire (distinctive feature) absent/weak and roof reads hip vs gabled shingled; two covered entrances/bay rhythm inferred, NPS not digitized.
footprintProblem: none

## Assessment
Single-story red-brick schoolhouse scale and 315 m2 footprint match substitute description.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add bell tower/spire, gable roof and two entrances from published photo; re-judge when NPS digitized.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: bell tower made taller and narrower with a steeper spire (total height now 8.6 m), belfry arch openings on front and side, tower string course/cornice and white corner trim, both entrances covered (posts + gablet/beam), gabled shingled roof retained with a gable window, and white window heads/sills with dark glass (accent palette corrected from white to dark so windows read as glass, white trim carried by the trim material). Substitute-source/inferred bay rhythm retained; NOT NPS-photo-reviewed.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Substitute-source (NPS not digitized): distinctive bell tower/spire still reads small against a hip-like shingled roof mass; bay rhythm inferred.
footprintProblem: none

Assessment: Taller narrower tower/belfry arches, both covered entrances and white trim/dark glass improved; not NPS-photo-reviewed.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
