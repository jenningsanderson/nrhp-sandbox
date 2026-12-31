---
nrhp_ref: '86003411'
name: Holland Congregational Church
state: vermont
county: Orleans
city: Holland
address: W. Holland Rd.
gers_id: 8dbf6ab5-60d9-4649-a7a7-319825a71603
status: finished
held_reason: null
lon: -72.036812475
lat: 44.9695217
eave_height_m: 6.8
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003411
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.036812475
  lat: 44.9695217
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a350604b590252c0696e85b01a7c4640b9e2e2a85c0252c0e09ee74f1b7c46401e7a41fa5c0252c0bed474e2177c46403d88539c590252c047a41243177c4640a350604b590252c0696e85b01a7c4640
  bbox:
  - -72.0369249
  - 44.9694599
  - -72.0367001
  - 44.9695835
publishable: true
---

# 86003411 — Holland Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- White Greek Revival gable-front church, 2-story rectangular post-and-beam, 3 bays west front x 4 deep, fieldstone foundation, clapboard, black asphalt roof replacing slate.
- Square three-stage inset steeple over entrance: plain first stage, set-back bell stage with corner pilasters, frieze/boxed cornice, blind segmental-arch louvres, pyramidal roof, rooster/hen weathervane.
- Recessed central double-leaf doors with architrave/frieze/cornice, 2/2 windows flanking and above; north/south three large stained-glass windows with central mullion; rear unadorned. Photo west/south.

## Match decision

Chosen 8dbf6ab5 score57.7 name-sim 1.00 dist7.3m 16.4x11.8m; rejected nearer 86f6724d (4.1m unnamed) as adjacent fragment/neighbour. Anchor = footprint ring vertex-mean (-72.036812475, 44.9695217), never the
NRHP point (-72.03668579899994, 44.96939824300006). Identity: confident (name-sim 1.00, 7.3m).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.2m, steeple to 19.5m from 2-story church + 3-stage steeple photos; Overture height 16.0m corroborates steeple scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
