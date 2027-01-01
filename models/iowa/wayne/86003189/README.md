---
nrhp_ref: '86003189'
name: Nelson Round Barn
state: iowa
county: Wayne
city: Allerton
address: CR J46
gers_id: 411cfffe-6b07-4988-be10-361a38b01957
status: held
held_reason: "IDENTITY/FOOTPRINT GATE still fails: no Overture footprint is this barn; retained GERS is a 6.1x7.2 m (41.2 m2) rectangle, wrong for the documented 50-ft-diameter (~182 m2) true-round barn, and the model is centred on the NRHP locator point offset from the footprint anchor. Stage-5 solid white siding now reads correctly (open-framing strips removed), round drum/conical roof/cupola match inventory text, but photos are not digitized (placeholder only) so door/stable-window/loft placement remains regularised invention."
footprint_problem: missing
lon: -93.34576118
lat: 40.70662610
eave_height_m: 5.2
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003189
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 4.0, openings_bays: 2.5, features: 3.0, materials_color: 3.5, footprint_fit: 1.0}
  footprint_problem: missing
  held_reason: "IDENTITY/FOOTPRINT GATE: no Overture footprint is this barn. Retained GERS 411cfffe is a 6.1x7.2 m (41.2 m2) rectangle, a wrong building for the documented 50-ft-diameter (~182 m2) true-round barn; model is centred on the NRHP locator point, offset from the footprint anchor, so GERS link/placement are unverified. Nomination photos are not digitized (placeholder only; tiny inventory photo in Text), so door/window placement is regularised invention."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.34576118
  lat: 40.70662610
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008a88ac7f215657c0607825c9735a4440ad026b8b215657c01900aab8715a44405b947e67205657c0a28790a9715a44406cba545b205657c0e9ff0bba735a44408a88ac7f215657c0607825c9735a4440
  bbox: [-93.3457974, 40.7065937, -93.3457249, 40.7066585]
publishable: false
---

# 86003189 - Nelson Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429)
and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed)

- Inventory/thematic nomination (Section 7 equivalent): 1912 true-round dairy barn, 50 ft diameter, dimension plank framing (curved plates of 1x6 planks), vertical board siding, well-preserved roofline, cupola intact, original cladding, open interior with perimeter stanchions; boundary a 90 ft diameter circle centred on the barn; present use stable at nomination.
- Photos PDF not digitized (placeholder page only, cache-first fetch); small inventory photo in Text PDF (view to NE) seen. Secondary summary: white vertical siding, conical roof, aerator; barn extant as International Center for Rural Culture and Art site east of Allerton. Mapillary: no coverage within 400 m.

## Match decision

**No candidate is this barn; no reassignment made.** Top candidate `411cfffe` (score 32.6, 7.4 m) is a 6.1x7.2 m rectangle, 41.2 m2, west of the NRHP point -- far too small and the wrong shape for a 50 ft (15.24 m, ~182 m2) round barn. Searched all wave-1 Overture buildings within 300 m: none round or ~15 m across (next 95 m2 at 68 m, 174 m2 rectangle at 84 m). **footprintProblem: footprint absent/wrong in Overture; FOOTPRINTS/GERS retained provisional from the index match, model is the documented round barn centred on the NRHP locator point, offset (+10.4, +4.1) m from the footprint-ring vertex-mean anchor. Coordinator: index should record footprintProblem / unmatched-in-Overture rather than a verified GERS link. Anchor unverified.**

## Stages

1. Massing: 15.24 m diameter round wall, conical roof, cupola with cap, foundation ring, centred on NRHP point.
2. Openings/features: large south sliding door + track, perimeter stable windows, loft openings, cupola louvres.
3. Materials/refinement: vertical board-and-batten rhythm strips, eaves plate, cupola cornice/aerator; white siding, grey-brown roof. Candidate = stage 3, HELD.

## Palette / heights

White vertical siding, grey-brown conical roof. Eave 5.2 m, roof apex 10.0 m, cupola/aerator 11.7 m (inventory photo proportion; diameter documented).

## Gaps

- No digitized nomination photos; door/window placement regularised from inventory photo scale and barn type, not surveyed.
- GERS/footprint link is provisional and wrong (see footprintProblem); placement rests on NRHP locator point.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 2.70 (massing/roof 4.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 1.0); footprint_problem: missing; status: held. Largest discrepancy: IDENTITY/FOOTPRINT GATE: no Overture footprint is this barn. Retained GERS 411cfffe is a 6.1x7.2 m (41.2 m2) rectangle, a wrong building for the documented 50-ft-diameter (~182 m2) true-round barn; model is centred on the NRHP locator point, offset from the footprint anchor, so GERS link/placement are unverified. Nomination photos are not digitized (placeholder only; tiny inventory photo in Text), so door/window placement is regularised invention. Fixes: Coordinator: record footprint missing / unmatched-in-Overture (do not present retained GERS as verified), rematch in latest Overture or site-verify centre; obtain digitized/substitute photos before fixing door, stable-window and loft-opening positions; make white board-and-batten read as solid siding, not open framing. Regression/detail: Round drum, conical roof and intact cupola/aerator silhouette match inventory text; openings are regular but unevidenced in count/position. No spire/finial invented beyond documented cupola. Full review in `JUDGE.md`.

## Stage 5 fix (held pending re-judge)

White board siding made solid: the stage-3 trim board-and-batten strips that read as open framing were removed, leaving the solid drum with skirt/eaves bands. The identity/footprint gate itself cannot be fixed in geometry: footprint_problem remains missing, the retained GERS is a wrong 41 m2 rectangle and is NOT presented as verified; coordinator rematch in latest Overture / site-verified centre and digitized photos are still required before door/window positions can be evidenced. Rebuilt `sculpt.py` (clean, no arguments) to `candidate.gltf`, saved as `rounds/stage-5.gltf`, and re-rendered `render.png`. Status remains **held** with the stage-3 judge scores above unchanged; this round addresses the judge's largest discrepancy and awaits independent re-judge (no new score claimed).

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 2.80 (massing/roof 4.0, openings/bays 2.5, features 3.0, materials/color 3.5, footprint fit 1.0); footprint_problem: missing; status: held; publishable: false. Prior mean 2.70 (+0.10). Largest discrepancy: IDENTITY/FOOTPRINT GATE still fails: no Overture footprint is this barn; retained GERS is a 6.1x7.2 m (41.2 m2) rectangle, wrong for the documented 50-ft-diameter (~182 m2) true-round barn, and the model is centred on the NRHP locator point offset from the footprint anchor. Stage-5 solid white siding now reads correctly (open-framing strips removed), round drum/conical roof/cupola match inventory text, but photos are not digitized (placeholder only) so door/stable-window/loft placement remains regularised invention. Fixes: Coordinator rematch in latest Overture or site-verify centre and record footprint missing/unmatched (do not present retained GERS as verified); obtain digitized/substitute photos before evidencing openings. No geometry fix can pass the identity gate. Regression/detail: Improvement without regression: solid siding, skirt/eaves bands, conical roof and cupola/aerator silhouette intact; openings regular but unevidenced; no spire/finial beyond documented cupola. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
