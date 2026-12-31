---
nrhp_ref: 93000774
name: Kilauea Plantation Head Bookkeeper's House
state: hawaii
county: Kauai
city: Kilauea
address: 2421 Kolo Rd.
gers_id: c86c60a1-6555-4c58-aa37-009629b99fcb
status: held
held_reason: 'identity questionable: pair assignment by address order only (2421=south
  c86c60a1), near coin flip vs 93000775; pending TMK parcel confirmation'
lon: -159.409946
lat: 22.2050355
eave_height_m: 3.0
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000774.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000774.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000774
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity questionable: pair assignment by address order only (2421=south
    c86c60a1), near coin flip vs 93000775; pending TMK parcel confirmation'
  sculptor_agent: a570287c-9c84-4002-8a5a-a0f400d3b173
  judge_agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.409946
  lat: 22.2050355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df50f86c1ded63c09ce1067c7e343640df3653211eed63c0f25cdf878334364032772d211fed63c02028b7ed7b3436403291d26c1eed63c0c9acdee176343640df50f86c1ded63c09ce1067c7e343640
  bbox:
  - -159.41005
  - 22.204939
  - -159.409842
  - 22.205132
publishable: false
---

# 93000774 - Kilauea Plantation Head Bookkeeper's House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here.

## Evidence (nomination Section 7, read; Photo p.1, viewed)

- "The Head Bookeeper's House, located at 2421 Kolo Road, was completed in 1930... original cost $5699.40"
- "The one story, hipped roof house is built of stone. The roof is presently covered with brown composition shingles"
- "originally entered through a porte cochere. The superstructure of the porte cochere was destroyed by the 1982 hurricane Iwa and only the bases of the stone columns remain. Three steps from the former porte cochere lead to the porch, which is paved in pink tinted concrete"
- "French doors from the porch lead into the living room. The room has a fireplace and is 16' x 26'"
- Four bedrooms (incl. bedroom/office off porch), dining room, kitchen/pantry; "casement windows are of multiple sizes, with either 4, 6, 8, 9, 10, 12, or 15 panes"
- "A small stone garage is located to the west of the house" with shed carport and stone storage behind (separate, not modelled).
- Photo p.1: long stone front, tall casements left, porch under main hip right with stone piers, no porte-cochere superstructure.

## Match decision - PAIR TRAP (93000774 / 93000775)

Both refs share an identical NRHP point inside southern candidate `c86c60a1` (221.0 m2, 18.0 x 12.4 m); northern candidate `4d6c47ed` is 20.8 m away (171.6 m2, 16.7 x 10.5 m). One GERS each assigned, no sharing: **93000774 (2421) = southern `c86c60a1`; 93000775 (2457) = northern `4d6c47ed`**, by address order: Kolo Rd numbering increases northward (Kilauea Elementary School is 2440 Kolo Rd, even-numbered across the road north of the pair; 2518/2521 Kolo Rd are further north-west along the road), so 2421 is encountered before 2457 travelling north, matching south-then-north footprints. Tax Map Keys are adjacent parcels (Bookkeeper 5-2-09:4, Luna 5-2-09:03).
Counter-evidence, honestly recorded: size points the other way - Luna rooms are larger (living 18x29.5 ft vs 16x26 ft, cost $6285 vs $5699) yet is assigned the smaller footprint, though Bookkeeper has 4 bedrooms + office vs Luna 3 bedrooms; and a large footprint west-northwest of the northern house could be read as the Bookkeeper garage "west of the house". Porte-cochere state does not discriminate in current ML footprints (Bookkeeper's destroyed 1982; Luna's intact in 1991 photo but reported destroyed by Hurricane Iniki 1992). **Assignment is therefore identity-questionable, close to a coin flip weighted by address order; both houses flagged held.** Each sculpted individually from its own nomination/photo regardless.

## Stages

1. Massing: stone body + SE porch strip under one hip roof spanning footprint.
2. Openings/features: tall front casements, French doors, porch stone piers, three steps, destroyed porte-cochere stone column bases only (no superstructure, per nomination), end/back windows.
3. Materials/refinement: foundation/eave bands, fireplace chimney, casement muntins. Candidate = stage 3.

## Palette / heights

Field-stone walls (stone texture), brown composition hip roof, pink concrete porch (trim approx.). Eave 3.0 m, ridge 5.0 m (photo proportion; Overture ML height 4.61 m lower, flagged), chimney 5.75 m.

## Gaps

- Identity vs Luna house questionable (above) - judge/coordinator to confirm parcel mapping if possible.
- Garage/carport/storage west not modelled; porch extent and window positions inferred from photo + plan text; unseen elevations inferred.

## Judge reviews

# Judge — 93000774

Sculptor: a570287c-9c84-4002-8a5a-a0f400d3b173
Judge agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657 (independent)
Method: Section 7 read first from cached nomination text, nomination photos viewed, candidate.gltf rendered with pipeline/render_gltf_png.py plus an opposite isometric view, footprint fit checked against kauai-work/candidates.json, wall texture extracted (render tool ignores textures and shows walls beige — not scored as beige), README claims checked last. No OSM Overpass used.
Pages: Text Section 7 (form p.3 + continuation p.1); Photo p.1 (stone front, tall casements, porch with stone piers, no porte-cochere superstructure).

Assessment: One-story stone bungalow under brown composition hip roof, porch strip under the main roof on stone piers, three tall regular front casements, French doors to the porch, three steps, and — critically — only the two stone column bases of the destroyed porte cochere, with no superstructure, exactly as Section 7 describes post-Hurricane-Iwa. Stone wall texture and brown roof match; pink-tinted porch concrete is only approximated by cream trim. Footprint c86c60a1 (221.0 m2) contains the NRHP point and model bounds (~22.8 x 23.0 m incl. bases/overhang) fit the rotated 21.4 x 21.3 m extent. Garage west correctly flagged not modelled. Front casements are more uniform than the documented mixed 4-15-pane sizes, and porch-back openings read small in render, but placement is plausible.

Regression/detail: Porte-cochere state correct (destroyed bases only — the key discriminator vs 93000775's intact one, and the sculptor did not confuse them); window regularity acceptable though pane-count variety is flattened; stone piers/bases use stone texture; silhouette long, low, hip-roofed as photographed.

Final scores: 4/3.5/4/4/4 = 3.90
Largest discrepancy: Mixed-size casements (4/6/8/9/10/12/15 panes) rendered as uniform tall casements; pink porch concrete not coloured.
Identity: QUESTIONABLE, separate from model quality. Both pair refs share an identical NRHP point inside this southern footprint; assignment of 2421 Kolo Rd to the southern house rests on address order (numbering increasing northward, school 2440 across the road). That is a reasonable weighting but not proof: counter-evidence (Luna's larger rooms/cost vs this larger footprint; possible garage reading west) is real, and my independent address search found no parcel-level confirmation. Near-coin-flip weighted by address order is an honest label; keep identity-questionable flag until parcel/TMK geometry confirms. The model itself is faithful to the Bookkeeper nomination regardless of which footprint it sits on.
Verdict: **PASS**
Fix instructions: None required for the model. Coordinator: retain identity-questionable flag; confirm via TMK 5-2-09:4 parcel geometry if obtainable.
