---
nrhp_ref: '81000656'
name: O'Brien County Courthouse
state: iowa
county: O Brien
city: Primghar
address: Fir Ave., Courthouse Square (15th/16th Sts.)
gers_id: 09bb00e9-0bc4-4d38-9e44-91dc3f1108a5
status: finished
held_reason: null
footprint_problem: none
lon: -95.62758428
lat: 43.08679685
eave_height_m: 11.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000656
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.62758428
  lat: 43.08679685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000a441c01028e857c0bfc0070a178b4540b67e9f1628e857c013e2804c218b454031bced9d2ce857c096647847218b4540541fa3972ce857c04243ff04178b4540a441c01028e857c0bfc0070a178b4540
  bbox: [-95.6277232, 43.08664, -95.6274454, 43.0869537]
publishable: true
---

# 81000656 - O'Brien County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, PASS**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination/inventory description read; photos viewed)

- Inventory: 1915-17, Smith & Loeffer, granite+limestone, austere Beaux Arts, rather large windows, aluminum sash/doors.
- Photos (east front, north end): raised basement + two tall floors, five central paired-window bays between pilasters, single end bays, heavy cornice, flat parapet, central entrance.

## Match decision

Top candidate `09bb00e9` accepted: point-in-footprint, 783.0 m2, 22.6x34.7 m rectangle matching a large courthouse. **footprintProblem: checked, not assumed — plain rectangle with no entrance/cornice projection, and Overture height 5.36 m contradicts the basement+two-tall-floor photos (~12 m modelled); east-front orientation inferred from Fir Ave./long facade. Anchor unverified.**

## Stages

1. Massing: Limestone block 34.7 (N-S) x 22.6 m, basement+2 floors, cornice/parapet to 12.0 m, pilastered east front.
2. Openings/features: doors, windows, entrance features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette below. Candidate = stage 3, PASS.

## Palette / heights

Wall [0.72, 0.68, 0.6, 1], roof [0.3, 0.3, 0.3, 1], accent [0.18, 0.22, 0.26, 1], texture ashlar.
Eave 11.2 m, total 12.0 m (photo proportion / documented size).

## Gaps

- West/south elevations not photographed; windows regularised.
- Front orientation inferred, to confirm at judge stage.

## Independent judge (2026-12-31, did not sculpt)

Verdict **PASS**, mean 3.50 (massing/roof 4.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0); footprint_problem: none; status: finished. Largest discrepancy: Central entrance and heavy cornice are understated; paired windows are regular but glazing triangulation makes panes read bow-tied in render. Rectangle footprint point-in, 22.6x34.7 m, matches courthouse; Overture height (5.36 m) contradicted by photos and correctly overridden. Fixes: Optional polish: deepen cornice, mark central entrance steps/doors, confirm east-front orientation on site/Mapillary. Regression/detail: Bays regular/symmetric, no complexity-without-evidence; silhouette flat parapet correct, no tower/cupola invented. Full review in `JUDGE.md`.
