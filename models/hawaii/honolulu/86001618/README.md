---
nrhp_ref: "86001618"
name: Coke, James L., House
state: hawaii
county: Honolulu
city: Honolulu
address: 3649 Nuuanu Pali Dr.
gers_id: 43a0ee8e-e751-42aa-93a2-a4871151fb59
status: held
held_reason: "HELD mean 3.20 after stage-5 fix: assumptive match score 29.8 (<34), wing assignment inferred; X-muntin glazing and side-facing garage opening vs front photo"
footprint_problem: unsure-match
lon: -157.8287146
lat: 21.345433083333333
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001618
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "HELD mean 3.20 after stage-5 fix: assumptive match score 29.8 (<34), wing assignment inferred; X-muntin glazing and side-facing garage opening vs front photo"
  review_status: "independent re-judge after stage-5 fix (rejudge-5.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8287146
  lat: 21.345433083333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 010300000001000000070000005131cedf84ba63c0000e901e75583540bf7c57a985ba63c0a4c112b46e5835406e19cb4f85ba63c063f261516c583540c2bb010b85ba63c0985b10806e5835400daa0d4e84ba63c0be5d407969583540815ce2c883ba63c0bcc161b36d5835405131cedf84ba63c0000e901e75583540
  bbox: [-157.8288161, 21.3453594, -157.828587, 21.3455371]
publishable: false
---

# 86001618 - Coke, James L., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 3,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict HELD (independent judge, mean 2.50; see JUDGE.md), stage-5 fix applied, independent re-judge pending.

## Evidence

Two-story double-wall house, brick painted white + wide clapboard, hipped roof with overhanging eaves/exposed rafters, double-L single-depth plan: gable-roofed right front wing (living room), hipped left rear wing (garage + former maid's quarters), brick first story / clapboard above at front, three-car garage left, red clay tile front terrace, recessed brick entry, plate-glass + 6/6 sash, bay window, sliding doors. Front photo (looking east) + rear/interior viewed; B/W, colours: white documented, roof assumed.

## Match decision

Nearest candidate 43a0ee8e, 10.2 m, score 29.8, margin over larger neighbours (19.3/18.3); 211 m2 L-shaped plan matches documented double-L plan. Assumptive nearest<=25 m convergence, flagged.

Footprint problem: assumptive match (score 29.8 <34); garage/front-wing assignment within L inferred from photo.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

5. Fix round (judge HELD, mean 2.50; verdict stays HELD pending independent re-judge): both storeys white/pale (white-painted brick below, clapboard above), red-brown reserved for the clay-tile terrace and windows re-toned dark glass; garage/maid wing pulled out as its own 1-storey hipped mass with wide three-car opening; white chimney added; bay window, recessed entry with rounded piers, plate glass flanked by 6/6 sash, sliding terrace doors. Eave 5.8 m, total 8.6 m (chimney).

## Palette / heights

Eave 5.8 m, total 7.6 m. Wall [0.94, 0.93, 0.89, 1], roof [0.52, 0.48, 0.44, 1],
accent [0.55, 0.32, 0.24, 1], texture clapboard. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Which L lobe is garage vs living wing inferred; terrace extent approximated; roof colour assumed.
