---
nrhp_ref: "98000974"
name: "Schofield Barracks Stockade"
state: hawaii
county: Honolulu
city: Schofield Barracks
address: "Lyman Road, Schofield Barracks Military Reservation (vicinity Wahiawa)"
gers_id: 1b1a7e37-054c-4ce2-aed4-46ca3c017b21
status: finished
held_reason: null
footprint_problem: none
lon: -158.05257595555557
lat: 21.483640944444446
eave_height_m: 4.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000974.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000974.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000974
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 4.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (stage-3) PASS, no fix/re-judge needed; see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -158.05257595555557
  lat: 21.483640944444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000a00000036be405aadc163c0716f230ad27b35402d663a2aadc163c0d7b90e7adb7b3540d9d77047aec163c0a7a503a3dc7b3540566c825eaec163c0cd0358e4d77b354021110995aec163c0f1a8e793cb7b35404a31f614afc163c0d3eb600ecc7b35405591c0d5b0c163c0730b02d0cd7b35407f3e80fbb0c163c02aa67796c57b35404b6540acadc163c0fc7502f5c17b354036be405aadc163c0716f230ad27b3540
  bbox: [-158.0528543, 21.4834283, -158.0523883, 21.4838354]
publishable: true
---

# 98000974 - Schofield Barracks Stockade

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/, rendered
render.png and compared with photo evidence. No generic generator, no
photo textures. County index/README are the coordinator's; not touched.

## Evidence

Nomination Text Section 7 read in full (cache) + Photos 1-4 viewed (exterior, guard tower/courtyard wall, courtyard, cells) per judge. Text: 1918 one-story concrete stockade, L plan, sections 42x112 ft and 42x96 ft (east wing extended 24 ft north 1956, CMU), exterior walls enclose inner L creating two courtyards; courtyard wall 6 in thick, 10 ft high, buttresses at 12-ft intervals; low-slope concrete gable roof, tar-and-gravel; small wood guard watch tower at outer corner of courtyards with concrete steps; wood 6/6 double-hung windows, steel grills, three skylights.

## Match

Point-in-footprint, score 90, named Building 3010, 1,013.7 m2 vs modelled wing area ~1,026 m2 per judge; courtyard walls and tower outside footprint as documented.

## Stages

1. Massing: L wings, low-slope gable roofs, guard tower.
2. Openings/features: courtyard walls/buttresses, window rows, gate, tower steps.
3. Materials/refinement: dark lower band, eave bands; candidate judged PASS (mean 3.60, no category <3, footprint fit 4.0). README created in fix round only; geometry not changed (judge fix suggestions -- sparser 6/6 openings, skylights, tapered tower -- not applied to a passing model in this round).

## Palette / heights

Wall [0.88, 0.85, 0.78, 1], roof [0.5, 0.5, 0.48, 1], accent [0.25, 0.25, 0.24, 1], texture concrete.
Eave 4.0 m, total 8.6 m (see sculpt.py; estimated from
text/photo proportions against footprint except where text dimensions noted).

## Judge summary (prior, intact)

Independent judge, stage-3 candidate: mean 3.60, verdict PASS.
Full scores, largest discrepancy and fix instructions in JUDGE.md.
PASS stands; README-only round, geometry unchanged.

## Gaps

Footprint problem: none. Courtyard divider wall inferred; window rows denser/larger than photos and three skylights missing (judge largest discrepancy, PASS nonetheless); 1956 CMU extension not distinguished; legacy stage parameters remain in write_model (geometry untouched this round).
