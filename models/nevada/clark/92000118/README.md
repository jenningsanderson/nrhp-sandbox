---
nrhp_ref: 92000118
name: Overton Gymnasium
state: nevada
county: clark
city: Overton
address: N. West Thomas St. W of jct. with S. Anderson St.
gers_id: d37297aa-f93d-4283-b712-491dce1c2b96
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.44775792857142
lat: 36.54195573214285
eave_height_m: 6.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000118
anchor:
  lon: -114.44775792857142
  lat: 36.54195573214285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000218e1ab8a89c5cc0a6b915c26a454240f70e6db6a89c5cc09fdc007d6c454240a260c614ac9c5cc0da988d846c454240d2fb6b1eac9c5cc0fedbc0786145424027aa12c0a89c5cc0c21f347161454240d3abb7bca89c5cc08b146f096545424046cc913aa69c5cc00e9766046545424099caec3da69c5cc0fe7f9c3061454240aa2fa6f4a79c5cc0517ef733614542403fef7cf5a79c5cc00415fa056045424072edfabbad9c5cc0520e661360454240302c7fbead9c5cc0dcfde0325d454240ac5e341aaf9c5cc030fc3b365d454240be9b1320af9c5cc080553f8056454240af2e5d77a99c5cc0c81baa735645424086afaf75a99c5cc091442fa358454240884b8e3ba59c5cc02c09f59958454240a6a9543fa59c5cc01c0cd011544542406734a8ecaa9c5cc0d545651e5445424085926ef0aa9c5cc0ddb820b64f45424024021fcda29c5cc01342aca34f4542401ee626c5a29c5cc020ff16ae58454240a154b1e7a19c5cc0f67f69ac58454240b9967fe3a19c5cc0b2ac45555d4542403628f5c0a29c5cc0dc2bf3565d454240dc0da2b5a29c5cc07c821f306a4542405d67e844a79c5cc0767d303a6a45424093077d44a79c5cc052bbbabe6a454240218e1ab8a89c5cc0a6b915c26a454240
  bbox:
  - -114.4481888
  - 36.5414929
  - -114.4473809
  - 36.5423742
publishable: false
footprint_problem: merged-campus
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000118 — Overton Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Overton Gymnasium (1930s PWA, N West Thomas St). NPS Text + Photos 1-2 viewed: symmetrical one/two-story cast concrete + tinted brick-sized concrete block, 60x130 ft, low-pitched hip roofs asphalt shingles, central entry frontispiece + inset end walls three-part north facade, sidewall pilasters five bays, tall round-arched steel windows sidewalls (covered), three steel sash windows central bay above entry separated by column pairs, terra-cotta frontispiece with four fluted Tuscan columns, round-arch door fanlight/keystone, porthole windows, tablets, entablature/cornice. Modelled ONLY gymnasium block at documented dimensions inside merged school-complex footprint.

## Match decision

ACCEPT top with merged-complex flag: score 39.6, 0.4 m, margin 25.7, but 4438.2 m2 outline is whole school complex vs documented gym 60x130 ft=725 m2; no separate gym footprint in candidates (next 2362 m2 block west is other school building). Gym placed at NRHP-point side of merged outline; footprint fit low, anchor unverified.
Anchor = footprint ring vertex-mean (-114.44775792857142, 36.54195573214285),
never the NRHP point [-114.44791045399995, 36.54199739400008]. Footprint 4438.2 m2,
dist 0.4 m, score 39.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 8.4 m. Eave 6.4 m, hip ridge 8.4 m (gym volume + two-story frontispiece) from photos; Overture merged height 5.45 m rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): terra-cotta frontispiece strengthened with larger Tuscan columns, capitals/bases, fanlight disc over the round-arch entry, tablets, portholes retained, and cornice cap; five-bay sidewall pilasters added along both long sidewalls with arch keystones. Merged-campus footprint flag retained: the documented 60x130 ft gymnasium stays placed inside the merged school-complex outline; no separate gym footprint exists in the candidates. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 92000118 Overton Gymnasium

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Gymnasium 60x130 ft placed inside 4438 m2 merged school-complex footprint; terra-cotta frontispiece columns, fanlight, portholes and five-bay pilasters weak.
footprintProblem: merged-campus

## Assessment
Low hip gym volume, round-arch side windows and entry frontispiece intent present at NRHP-point side.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Split gym footprint, build frontispiece with Tuscan columns/fanlight/tablets and side pilaster bays.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: terra-cotta frontispiece strengthened with larger Tuscan columns, capitals/bases, fanlight disc over the round-arch entry, tablets, portholes retained, and cornice cap; five-bay sidewall pilasters added along both long sidewalls with arch keystones. Merged-campus footprint flag retained: the documented 60x130 ft gymnasium stays placed inside the merged school-complex outline; no separate gym footprint exists in the candidates.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Documented 60x130 ft gymnasium sits inside 4,438 m2 merged school-complex footprint; frontispiece is small at the far end in render.
footprintProblem: merged-campus

Assessment: Tuscan columns/fanlight/tablets/portholes and five-bay pilasters/keystones improved; footprint problem unchanged.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
