---
nrhp_ref: 08000855
name: Pollard Block
state: vermont
county: Windsor
city: Cavendish
address: 7 Depot St.
gers_id: b36131eb-c42d-4322-aad8-f92f25468a13
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified
  (text-only): elevator tower enlarged/projecting with mansard cap and arched windows, bracketed awning,
  dentiled frieze, pilasters and plate-glass storefront, ell articulated. Still held: documented flat
  roofs still model as steep dark slabs, the 1990s ell is a huge largely blank block, tower cap is a pointy
  pyramid not a mansard profile.'
lon: -72.63802904166667
lat: 43.38260771666666
eave_height_m: 10.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000855.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000855.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000855
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Stage-5 fix verified
    (text-only): elevator tower enlarged/projecting with mansard cap and arched windows, bracketed awning,
    dentiled frieze, pilasters and plate-glass storefront, ell articulated. Still held: documented flat
    roofs still model as steep dark slabs, the 1990s ell is a huge largely blank block, tower cap is a
    pointy pyramid not a mansard profile.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2
  - 3
  - 2.5
  - 3
  - 2.5
footprint_problem: footprint merges main block + ell + tower; modelled as sub-blocks, Overture height
  3.1m is ML error ignored
sculpt: sculpt.py
anchor:
  lon: -72.63802904166667
  lat: 43.38260771666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f2834e63d62852c090c01f7efeb0454061ba5a38da2852c0f7b1dd98f9b04540d87dc7f0d82852c0f8ffcc7bf7b04540bcf7263cd72852c098a9a4a9f9b04540b1f61cfdd42852c0b84489f1f5b045402e1b9df3d32852c02e5b4645f7b04540ab538ac2d32852c05e83bef4f6b0454011926005d32852c0cf0a56e6f7b045409aa37d62d32852c0c8bdaf80f8b0454064becd2cd32852c0751b79c5f8b0454045292158d52852c01491065cfcb04540105b7a34d52852c079fa5289fcb04540f2834e63d62852c090c01f7efeb04540
  bbox:
  - -72.6383191
  - 43.3825056
  - -72.6378797
  - 43.3827665
publishable: false
---

# 08000855 — Pollard Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1895 three-story 4x8-bay Italianate wood-frame commercial block, cream clapboard, deep-red trim, flat roof, storefront facade + bracketed awning (Section 7).
- Mansard-roofed four-story elevator tower at southeast corner projecting from south wall; dentiled frieze, bracketed cornice, paneled corner pilasters.
- Large two-story 1990s ell south, flat roof, compatible clapboard. Photos PDF placeholder; text only.

## Match decision

confident (named, point-in-footprint, score 115). Chosen b36131eb-c42d-4322-aad8-f92f25468a13 score 115.0, dist 0.0m,
area 464.9m2, Overture height 3.136812210083008, name 'Pollard Block',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Pollard Block'"]. Anchor = footprint ring vertex-mean
(-72.63802904166667, 43.38260771666666), never the NRHP point [-72.63812601199999, 43.38264426500007].
Footprint problem: footprint merges main block + ell + tower; modelled as sub-blocks, Overture height 3.1m is ML error ignored.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.2m flat from 3 stories, tower 14.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: Text-only: flat roof modelled as steep dark slabs, 4-story mansard elevator tower shrinks to a small corner turret, 1990s ell is a huge blank beige block, storefront/awning/dentiled frieze/pilasters barely legible despite red trim bands.

Stage-5 changes, addressing that discrepancy first: elevator tower enlarged/projecting with steep mansard cap, crown band and arched windows each floor; bracketed sloped awning, dentiled frieze, paneled pilasters and plate-glass storefront; 1990s ell given awning, columns, storefront glass and trim band (windows dark glass, red trim retained). Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
