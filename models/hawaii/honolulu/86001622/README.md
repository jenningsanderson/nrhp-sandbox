---
nrhp_ref: '86001622'
name: Linn, R. N., House
state: hawaii
county: Honolulu
city: Honolulu
address: 2013 Kakela Dr.
gers_id: 9f598b83-da38-44c6-99f4-b0cfca931096
status: held
held_reason: "Coarse ML footprint, nearest 23.4 m score 16.6, wing split inferred; roof/entry detail below bar"
footprint_problem: unsure-match
lon: -157.824134
lat: 21.30508216666667
eave_height_m: 3.4
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001622
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "Coarse ML footprint, nearest 23.4 m score 16.6, wing split inferred; roof/entry detail below bar"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.824134
  lat: 21.30508216666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d63a71395eba63c0c3d32b65194e3540b80721205fba63c0a452ec681c4e35402331410d5fba63c092b3b0a71d4e3540b1169f0260ba63c05419c6dd204e35401c261aa460ba63c0c53bc093164e3540ac730cc85eba63c0815f2349104e3540d63a71395eba63c0c3d32b65194e3540
  bbox: [-157.824297, 21.304936, -157.824002, 21.305189]
publishable: false
---

# 86001622 - Linn, R. N., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD (see JUDGE.md), re-judge pending after fix rounds.

## Evidence

Single-story U-shaped Hawaiian-style cottage (second story underneath on hillside), double-pitched hip roof, shingle siding, overhanging eaves with carved exposed rafters, screened attic ventilators under eaves, paired 8-light casements in wings, right-of-centre oriental entry in main centre bay, large rear picture window flanked by 1x1 sash, moongate dining nook. Photo 1 of 1 viewed (looking SE at front elevation).

## Match decision

Chosen 9f598b83 (nearest, 23.4 m, score 16.6, 466.4 m2 ML footprint, 19.4x25.9 m in 65-deg frame). Nearest <=25 m with convergence: footprint scale fits the wide U-plan cottage in Photo 1 and no other candidate is within 29 m. ML outline is coarse/merged-looking, hence held.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/turret features.
3. Materials/refinement: trim bands, columns/brackets/rails, palette.
5. Fix round (judge HELD, mean 2.70; verdict stays HELD pending independent re-judge): main floor dropped to grade on the front/wings (single-storey cottage, Photo 1) with the lower storey confined under the centre block and exposed only on the downhill/rear side (extent inferred, grade slab masks it street-side); centre/wings each one clean double-pitched hip, no overlapping tiers; tall grouped 8-light casements on wing fronts; right-of-centre oriental entry at grade with pilasters/lintel, court steps removed; ventilator bands toned down to screened vents, carved rafter ends added. Moongate nook is interior-only (text) and not modelled. Eave 3.4 m, total 6.3 m.

6. Fix round (judge HELD, mean 2.70; verdict stays HELD pending independent re-judge): grade/court slab shrunk to the court and re-toned light (no longer a grey roof slab); eave overhang tightened so centre/wing double-pitched hips read as separate roofs; shingle coursing bands and pitch-break fascia on wing fronts.

## Palette / heights

Eave 5.9 m, total 8.3 m (estimated from nomination storeys/photos; no Overture height).

## Gaps

coarse ML footprint; wing/centre split and lower-storey extent inferred from nomination+photo. Footprint problem: coarse ML outline; U-plan wings/centre split inferred within footprint.
