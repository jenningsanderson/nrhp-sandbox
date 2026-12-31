---
nrhp_ref: 66000293
name: Iolani Palace
state: hawaii
county: Honolulu
city: Honolulu
address: 364 S. King St.
gers_id: bf0c6882-cf0b-4027-8322-46658825fa2a
status: held
held_reason: "roof too dominant; palace only complex"
footprint_problem: none
lon: -157.85876519166666
lat: 21.306815141666664
eave_height_m: 16.5
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000293
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "roof too dominant; palace only complex"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.85876519166666
  lat: 21.306815141666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e26366557abb63c06dffca4a934e3540295547337bbb63c0fe4465c39a4e3540d5acd8047dbb63c0f21da10b8f4e3540c669882a7cbb63c04fc939b1874e3540645353377cbb63c05672045f874e354023f197bb7bbb63c0cf86fc33834e35405c881fad7bbb63c0ec57f091834e354015973ecf7abb63c03293a8177c4e3540c85eeffe78bb63c043bf5bc5874e354086b1e0d979bb63c08d1079268f4e3540e5b919c979bb63c0f8dad8918f4e35405cbc69447abb63c02bc885b9934e3540e26366557abb63c06dffca4a934e3540
  bbox: [-157.8590111, 21.306581, -157.85852, 21.307049]
publishable: false
---

# 66000293 - Iolani Palace

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`).
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Quality verdict PENDING-REJUDGE after stage-5 fix.
README was missing and was restored from sculpt.py evidence in the
tranche-10 completion audit; the model was not resculpted.

## Evidence

140x100 ft, two stories over raised basement, facade 54 ft, six towers
central 76-80 ft, square campanile caps with concave Italian outline,
double lanais/porticos four sides, brick faced with cement, concrete
trim, light sanded paint. B/W photos viewed (gated front, side).
Barracks/bandstand/archives not modelled.

## Match decision

Score 120, point-in-footprint, candidate named 'Iolani Palace,
1307.7 m2, polygon-overlap 1.00. Barracks and State Archives
candidates rejected as separate named buildings.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.

## Palette / heights

Wall [0.88, 0.8, 0.66, 1], roof [0.34, 0.36, 0.38, 1], accent [0.28, 0.24, 0.18, 1], texture ashlar.
Eave 16.5 m (54 ft facade), total 24.4 m (80 ft central tower).

## Gaps

Complex - palace only; barracks, bandstand and archives not modelled.
Footprint problem: none for the palace footprint itself (judge: fits
140x100 ft); complex-partial in held reason only.

## Stage 5 fix (pending re-judge)

Prior judge: mean 3.30, HELD (JUDGE.md). Largest discrepancy: blank short
ends and straight-pyramid tower caps under a flat slab roof, facade ~2 m
too low. Stage 5 (`rounds/stage-5.gltf`): raised body to the documented
54 ft / 16.5 m facade and central tower to 80 ft / 24.4 m (corner towers
22.4 m); replaced flat slab with a low hip roof behind a parapet band;
rebuilt all six tower caps as stacked square frustums with the concave
campanile profile of Section 7; opened both short ends with double-lanai
porticos (slabs, columns, regular arched openings, rails, arched wall
windows/central door) matching the long facades; added regular lanai
arches between columns and balustrade/iron rails on both levels of the
long facades. Window rhythm kept regular throughout; no new detail
without text/photo evidence. Verdict/score not updated -- pending
independent re-judge.
