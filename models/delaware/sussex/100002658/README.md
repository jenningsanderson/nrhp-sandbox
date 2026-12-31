---
nrhp_ref: '100002658'
name: Godwin School
state: delaware
county: sussex
city: Millsboro
address: 23235 Godwin School Rd.
gers_id: 66c7212d-ef9b-4b08-b34b-885b55e87271
overture_version: 1
status: finished
lon: -75.346559
lat: 38.6006693
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002658.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002658.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002658
anchor:
  lon: -75.346559
  lat: 38.6006693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007d676ac82ed652c0f1c80ee0e34c434089e4750e2fd652c06242716ce24c43403c33c1702ed652c063e64c24e24c43405fad7f7c2ed652c033068ce4e14c4340cbaec5b82cd652c0992d5915e14c43400dfd135c2cd652c0df77c201e34c4340e8d841252ed652c0cd4e50d4e34c4340779329302ed652c01aec9799e34c43407d676ac82ed652c0f1c80ee0e34c4340
  bbox:
  - -75.3466221
  - 38.600619
  - -75.3464575
  - 38.6007042
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a56a741c-fb98-442c-ab94-13bcb97ae9c9
  judge_agent: 9007a949-e213-4d24-8c75-247268b664b0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002658 — Godwin School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1/2/3.gltf` saved; stage-3 = candidate geometry.

## Evidence
NPS Text Sec.7 + embedded photos pp.30-39; separate Photos PDF not digitized. No Mapillary. Quoted specifics are in the sculpt.py docstring.

## Match decision
Chosen top candidate 66c7212d score 140, dist 0 (point-in), 83.2m2, name match. Identity confident.
Anchor = footprint ring vertex-mean (-75.346559, 38.6006693), never the NRHP point.

## Stages / uncertainties
1 massing: main+vestibule gables. 2 openings: west door, 3+3 shuttered windows, blank east rear. 3 materials: white clapboard, dark-green trim/shutters/corner boards, brown asphalt, rafter tails, foundation vents. Privy (non-contributing) excluded. Foundation uses dark-green accent slot (brick color unavailable in 4-material palette).

## Judge reviews

# Judge review — 100002658 Godwin School (independent judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: The brick foundation is rendered as a prominent dark-green skirt/slab (accent material) instead of low red brick with louvered vents.
footprintProblem: none

Identity: Confident — point-in-footprint, name match "Godwin School", outline exactly encodes main block plus narrower west vestibule; privy correctly excluded as non-contributing.

- Massing/roof 4.0: Gable-front main block with lower, narrower west vestibule matches photos and footprint; roof pitches and eave/ridge heights are plausible. Vestibule reads slightly wide versus the documented 6'2.5" reconstruction, following the ML outline.
- Openings/bays 4.0: Three symmetrically placed shuttered windows per side, west entrance door, vestibule south window, and blank east rear wall all match Sec. 7/photos with regular rhythm. Shutters are solid green where photos show white raised panels with green frames.
- Features 3.5: Dark-green corner boards, ornamental rafter tails, foundation vents, and entrance steps present. No gable returns, plain door, and the foundation treatment (above) is the main feature error.
- Materials/color 3.5: White clapboard and dark-green trim/shutters are correct; roof brown is more saturated than the weathered grey-brown asphalt in photos, and the foundation colour is wrong (brick unavailable in palette, but green reads as painted skirting).
- Footprint fit 4.0: Model exactly fills the Overture outline (main 9.8x6.8 m + vestibule); only the vestibule width is ML-inflated.
