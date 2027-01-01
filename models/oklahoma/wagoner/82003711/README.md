---
nrhp_ref: '82003711'
name: McAnally, William, House
state: oklahoma
county: wagoner
city: Wagoner
address: 702 7th St., SE
gers_id: 859dd057-f4c6-4704-a0bb-2d734ee3cc74
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.367483
lat: 35.951204
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003711.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003711.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003711
sculpt: sculpt.py
anchor:
  lon: -95.367483
  lat: 35.951204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000000a85083884d757c0d7ad5406c4f9414003bffc0486d757c0efef2202c4f941407a200d0286d757c08c08104fc0f94140c75bf80b87d757c0cdc98b4cc0f9414091bb630c87d757c0c177f6f0c0f9414096ba1a8f88d757c06e799bedc0f94140a2db018d88d757c0998eef41bef94140917648d686d757c0814c2146bef941405cd6b3d686d757c0da63d817bff941401cae7a6583d757c01520651fbff941401cae7a6583d757c0aa69728cbff94140db4e5b2382d757c068a8f68ebff9414005ce082582d757c07997e6b1c1f941408ee2c1bb81d757c00e57bdb2c1f94140b8616fbd81d757c02bc65455c3f941404c8e3ba583d757c043082351c3f94140ec6ef9a383d757c0ba10ab3fc2f94140e0055b3684d757c02651d43ec2f941400a85083884d757c0d7ad5406c4f94140
  bbox:
  - -95.36771
  - 35.951119
  - -95.367293
  - 35.951295
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003711 — McAnally, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Territorial Homes text+photos: one-story L-shaped weatherboard 50x45ft cross-gable roof, east three-sided bay partial hip roof deck, 10ft balustraded porch extends 27ft front carved posts lattice trim brackets, tall sash windows lintels, rear addition compatible. Gazebo in photo not modelled. Photos viewed.

## Match decision

Chosen GERS `859dd057-f4c6-4704-a0bb-2d734ee3cc74` v4, score 90.0, dist 0.0 m,
area 417 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score90 but 417m2/40m extents merged neighbouring houses; modelled documented 50x45ft L house at point within merged footprint. Anchor = footprint ring vertex-mean (-95.367483, 35.951204), never the NRHP point
(-95.36738161199997, 35.95124893600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×13.7 m block at frame centre (9.15, 3.18), u at 0°,
   front N, roof cross, eave 3.6 m / total 6.2 m.
2. Openings: 4 front bays, 3 side bays, floors [0], window (0.9, 1.7) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.45, 0.46, 0.48, 1] accent [0.88, 0.82, 0.7, 1],
   texture clapboard.

Gaps/inference: footprint merged/too-big; L plan approximated cross-gable block+bay. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("footprint too-big: footprint merged/too-big") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003711 McAnally, William, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged/too-big
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Territorial Homes text+photos: one-story L-shaped weatherboard 50x45ft cross-gable roof, east three-sided bay partial hip roof deck, 10ft balustraded porch extends 27ft front carved posts lattice trim brackets, tall sash windows lintels, rear addition compatible. Gazebo in photo not modelled. Photos viewed. Model: 1. Massing: footprint-rooted 15.2×13.7 m block at frame centre (9.15, 3.18), u at 0°, front N, roof cross, eave 3.6 m / total 6.2 m. 2. Openings: 4 front bays, 3 side bays, floors [0], window (0.9, 1.7) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in scul Match: score 90.0, dist 0.0 m, area 417 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score90 but 417m2/40m extents merged neighbouring houses; modelled documented 50x45ft L house at point within merged footprint. Anchor = footprint ring vertex-mean (- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged/too-big
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
