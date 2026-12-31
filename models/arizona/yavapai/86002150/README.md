---
nrhp_ref: '86002150'
name: Edens House
state: arizona
county: yavapai
city: Cottonwood
address: 1015 N. Cactus St.
gers_id: 69a8a752-7292-452c-9382-140d8ebf4f28
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0279643
lat: 34.74831594
eave_height_m: 4.2
total_height_m: 5.18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002150
sculpt: sculpt.py
anchor:
  lon: -112.0279643
  lat: 34.74831594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e1eaa5cec8015cc0c94f4fc4c75f41407caf6bc5c8015cc07b922a40ca5f41409258f734cc015cc07bc03c64ca5f4140f793313ecc015cc0c97d61e8c75f4140e1eaa5cec8015cc0c94f4fc4c75f4140
  bbox:
  - -112.028091
  - 34.7482839
  - -112.0278791
  - 34.748364
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002150 — Edens House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity confident point-in; footprint 160.8m2 too-big, porch/front side inferred south.

## Evidence (Section 7 read; Photos PDF viewed)

1928 Edens House, Spanish Colonial Revival 1 story 35x25ft, flat roof, stepped parapet with tile overhang, 1/1 wood double-hung, central wood entry, open porch closed rail with flanking arches, flat porch roof parapet tile overhang, brick assumed. Photo in form viewed (rotated). NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `69a8a752-7292-452c-9382-140d8ebf4f28` v1, score 90.0, dist 0.0 m,
area 160.8 m², sources Esri Community Maps. score90 point-in, 160.8m2.
Identity: identity confident point-in; footprint deeper than 35x25ft form, porch/front side inferred south.
Anchor = footprint ring vertex-mean (-112.0279643, 34.74831594), never the NRHP point [-112.02798127799997, 34.74832306900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at -1.4°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.62, 0.36, 0.28, 1] / roof [0.4, 0.34, 0.3, 1] / accent [0.62, 0.32, 0.22, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 4.2 m / total 5.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): shrunk to documented 35x25ft plan centred in elongated footprint, entry centred on porch, symmetrical windows, brick palette/texture, stepped parapet with tile caps.

## Judge reviews

# Independent judge — 86002150 Edens House

Scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: model/footprint is elongated (160.8 m2, ~19 m long) vs documented 35x25 ft (81 m2) house
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Flat roof, stepped parapet tile-overhang bands, open porch with closed rail/flanking arches and regular 1/1-type windows match the Spanish Colonial Revival description. Central entry is offset from porch centre in code, stucco-pale palette conflicts with brick-assumed walls, and front/porch side is inferred south despite point-in identity.

Regression/detail check: Stage1->3 adds parapet steps/rail with regular openings; no shape regression. Fix plan proportions/entry alignment before adding detail.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: 160.8 m2 elongated footprint is too big for the documented 35x25 ft house and porch/front side is inferred south
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Shrunk to documented 35x25 ft plan centred in footprint (19.6 m to 11.1 m bbox width), entry centred on porch, symmetrical windows, brick palette/texture and stepped parapet with tile caps match Section 7/photo form. Open porch with closed rail/flanking arches legible; porch roof reads heavy/red in render.

Regression/detail check: Improvement over stage-3 elongation/offset entry; windows regular/symmetrical, no invented chimney/dormer/signage. Footprint/front-side inference alone holds it.
