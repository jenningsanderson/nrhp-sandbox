---
nrhp_ref: 91001544
name: Elberta Theatre
state: utah
county: box_elder
city: Brigham City
address: 53 S. Main St.
gers_id: f2499e4a-87e9-4011-936f-28c5754f7cc2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01531361666666
lat: 41.50923915
eave_height_m: 9.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001544
anchor:
  lon: -112.01531361666666
  lat: 41.50923915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000065df15c1ff005cc09341a49531c14440bff968ccff005cc0a74874852dc144401421753bfb005cc0b95741672dc144405df34f15f8005cc0b324404d2dc144408159a148f7005cc048e4164e2dc144405edfe23cf7005cc05e5cf45f31c1444065df15c1ff005cc09341a49531c14440
  bbox:
  - -112.0156127
  - 41.509195
  - -112.0150902
  - 41.5093257
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001544 — Elberta Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1917 Elberta (Capitol) Theatre: two-story red-brick/stucco Prairie School theatre in Main St commercial row, west principal facade wider than tall, flat top with gabled parapet at each end, cornice three-quarters up, second-floor sash apartment windows, inlaid light stucco vertical/horizontal panels, 1938 Art Deco marquee with sign boards, tall protruding vertical Capitol sign (lettering not modelled), long auditorium volume east. Photo p.1 viewed (W facade).

## Match decision

Point-in-footprint named 'Capitol Cinema', score 90, 596 m2 long E-W trace = facade+auditorium, margin 52.5; accepted.
Anchor = footprint ring vertex-mean (-112.01531361666666, 41.50923915),
never the NRHP point [-112.01511481699998, 41.50923013100004]. Footprint 595.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name Capitol Cinema. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.2 m, total 13.0 m. Facade parapet 9.2, vertical sign 13.0 m from photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Rebuilt west facade as the primary wider-than-tall volume (projected west, flat top, gabled parapet ends, cornice three-quarters up, inlaid stucco piers, apartment sash row); projecting Art Deco marquee with sign board and supports; tall vertical sign blade enlarged/raised to 14.6 m (TOTAL updated, no lettering); auditorium subordinated (lower/narrower).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 91001544

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 2.5, openings/bays 2.0, features 1.5, materials/color 3.0, footprint fit 4.0 (mean 2.60)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Theatre identity absent: west facade wider-than-tall composition, gabled parapet ends, stucco panels, Art Deco marquee and tall vertical sign reduce to a thin stick on a long auditorium box.

Fixes (next round, stage 5+): Rebuild west facade as primary volume: flat top, gabled parapet ends, cornice 3/4 up, apartment sash, inlaid stucco panels, projecting marquee + tall vertical sign (no lettering); subordinate auditorium.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: West facade/marquee/sign blade now read (rot1/rot2, hidden in SE) but facade volume is small vs long auditorium and sign is a thin stick.
footprintProblem: none

Justification: Gabled parapet ends, stucco piers, apartment sash landed; no regression. Below bar.
