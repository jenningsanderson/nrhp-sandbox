---
nrhp_ref: '83003226'
name: Miss Bellows Falls Diner
state: vermont
county: Windham
city: Bellows Falls
address: 90 Rockingham St.
gers_id: 7827a67e-0e8a-483c-8601-c38b8b5822b9
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix verified: car
  cut to 16x30 ft segmented barrel roof, end entrances, 8-sash band with red transoms/striping, glass-block
  vestibule and kitchen wing as distinct masses. Still held: kitchen roof reads gabled not hip, lettering
  is plain band, reassigned merged footprint.'
lon: -72.4466457
lat: 43.13537567142857
eave_height_m: 3.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003226
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix verified:
    car cut to 16x30 ft segmented barrel roof, end entrances, 8-sash band with red transoms/striping,
    glass-block vestibule and kitchen wing as distinct masses. Still held: kitchen roof reads gabled not
    hip, lettering is plain band, reassigned merged footprint.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: reassigned at published 90 Rockingham St coordinates; merged footprint includes vestibules/kitchen
  wing, barrel diner modelled within it; lettering plain band
sculpt: sculpt.py
anchor:
  lon: -72.4466457
  lat: 43.13537567142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000d24bd6f2941c52c0acfa01b4529145403185bd3f941c52c0462f59cb53914540c59a8015961c52c009af134d5691454095e535c0961c52c05133ff4355914540590f046d971c52c099b7ea3a5491454095ffda0b961c52c0a66bdc515291454078d2c265951c52c064ecdf5053914540d24bd6f2941c52c0acfa01b452914540
  bbox:
  - -72.4467423
  - 43.1353247
  - -72.4465484
  - 43.1354462
publishable: false
---

# 83003226 — Miss Bellows Falls Diner

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Miss Bellows Falls Diner 1941 Worcester Lunch Car #771: 16x30ft barrel-roof porcelain-enamel metal panels gray with red striping/lettering, band of 8 sash red transoms, end entrances, vestibules + hip-roof kitchen wing additions.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 7827a67e score 0.0, dist 0.0m, area 105m2; evidence ['reassigned at published 90 Rockingham St coordinates; merged footprint includes vestibules/kitchen wing, barrel diner modelled within it; lettering plain band']. Rejected neighbours: 585a64fe (18, 236m), 7cc20882 (3, 37m), 1b2b4091 (0, 297m). Anchor = footprint ring vertex-mean (-72.4466457, 43.13537567142857), never
the NRHP point ([-72.44708917399998, 43.13504140200007]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned at published 90 Rockingham St coordinates; merged footprint includes vestibules/kitchen wing, barrel diner modelled within it; lettering plain band.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 137°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   8 front bays, 2 side bays, window bands [(1.4, 2.7)].
3. Materials/refinement: ashlar texture, wall [0.78, 0.78, 0.76], roof [0.4, 0.4, 0.42];
   eave 3.0 m, roof ridge 4.4 m, overall 4.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.5, HELD): Barrel roof is present but over a 12.5x9.7 m box, roughly double the documented 16x30 ft (4.9x9.1 m) car; a centre front door replaces the end entrances, windows/foundation read as solid red panels, lettering is a small plain band, and the glass-block vestibules and hip-roof kitchen wing are absent.

Fix applied: Diner car cut to documented 16x30 ft (4.9x9.1 m) with a segmented barrel roof and end caps inside the merged outline; centre front door removed for end entrances, band of 8 sash with red transoms and red striping/lettering fascia on the long side (windows no longer solid red panels); glass-block vestibule and hip-roof kitchen wing added as distinct masses in the outline.
