---
nrhp_ref: '02001723'
name: Hunt Bass Hatchery Caretaker's House
state: arizona
county: maricopa
city: Phoenix
address: Phoenix Zoo Grounds, 455 N. Galvin Pkwy.
gers_id: 1c28b236-7671-4ddd-ae79-d22ea27592fa
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94727206
lat: 33.45210378
eave_height_m: 3.05
total_height_m: 5.18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001723.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001723.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001723
sculpt: sculpt.py
anchor:
  lon: -111.94727206
  lat: 33.45210378
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000f056f1a19ffc5bc0fe3a81fae0b94040ba884a7e9ffc5bc04b34ed07e1b940401419671d9ffc5bc04d9c8136deb940405c5837de9dfc5bc070a076aedeb94040cd5598639efc5bc0ceb0ac8fe2b940404f7633a39ffc5bc0aaacb717e2b94040f65be0979ffc5bc0dad42fc7e1b94040f689f2bb9ffc5bc08ddbc3b9e1b9404061e124cd9ffc5bc0ec9b4539e2b94040487f7912a2fc5bc08147af61e1b94040f4c29d0ba3fc5bc075e1ac2de1b940408ffd2c96a2fc5bc08e29b39cdfb940402a1e17d5a2fc5bc0e72cfd95dfb9404042d6ae64a2fc5bc09490fe4ddeb940409b351da6a2fc5bc03b8db454deb940408f8aff3ba2fc5bc047270120ddb940403cd1bf6ea2fc5bc0063873fedcb940400cc3ec0aa2fc5bc0609d19b3dbb940402a52616ca1fc5bc0b55f2d2dd9b94040e4219dcb9efc5bc031f1a20adab94040025251ab9efc5bc055850662d9b9404015da835a9dfc5bc043d25dc8d9b94040a90c88b59dfc5bc03075a103dcb94040c7b205299dfc5bc0d19a7a38dcb94040987384679dfc5bc029f4b006deb94040e494ca259ffc5bc0e247eb5eddb94040f056f1a19ffc5bc0fe3a81fae0b94040
  bbox:
  - -111.9474515
  - 33.4519402
  - -111.9470923
  - 33.4522266
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001723 — Hunt Bass Hatchery Caretaker's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1935 CCC cobblestone caretaker house 23.5x25.3ft, porch 6.5ft deep on three cobble piers, two front doors, eaves 10ft peak 17ft, small off-centre chimney, asphalt shingle roof, wood casements. Photo 1 viewed.

## Match decision

Chosen GERS `1c28b236-7671-4ddd-ae79-d22ea27592fa` v1, score 17.5, dist 22.5 m,
area 707.9 m², margin vs next listed candidate 1.0.
only nearby footprints are large zoo buildings; house modelled shrunk at west end of 708m2 merged/modern-complex footprint toward point; identity_held merged.
Anchor = footprint ring vertex-mean (-111.94727206, 33.45210378), never the NRHP point
(-111.94754152899998, 33.451812748000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): TEXTURE stone for cobblestone walls; porch piers narrowed, doors shifted clear of piers; flat panels. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 3.05 m / total 5.18 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.52, 0.44, 0.36, 1], roof [0.36, 0.3, 0.26, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stone. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 02001723 Hunt Bass Hatchery Caretaker's House

Scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged zoo-complex footprint: documented 23.5x25.3 ft house shrunk/offset to west end
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Small gabled cobblestone house form, 6.5 ft porch on three piers, two front doors, casement rhythm and small off-centre chimney match photo/text; porch shed roof merges into main gable. Openings bowtie and one door is obscured by porch pier. Palette from sculpt.py/README: brown-grey walls, asphalt-shingle roof, dark glass; TEXTURE=stucco does not read as cobblestone.

Regression/detail: porch attached with piers legible, chimney documented, no accent-black misuse, no unevidenced dormer/signage, no roofless range. Footprint 2 (<3): only nearby footprint is 707.9 m2 merged/modern zoo complex at 22.5 m, score 17.5, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: merged zoo-complex footprint: documented small house shrunk/offset to west end
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Flat panels, narrowed porch piers and doors shifted clear of piers fix the obscured-door defect; gabled cobblestone form, porch on piers, casement rhythm and off-centre chimney match photo. Palette/texture: brown-grey walls with TEXTURE=stone for cobblestone, asphalt-shingle roof, dark glass (renderer ignores texture). Regression/detail: porch attached/legible, chimney documented, no unevidenced dormer/signage; merged identity cap unchanged at footprint 2.
