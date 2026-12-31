---
nrhp_ref: 86000281
name: Young, Gen. Mason J., House
state: new-hampshire
county: rockingham
city: Londonderry
address: 4 Young Rd.
gers_id: 1cbd171d-f734-4e03-bda8-e879b7d198c7
overture_version: 1
status: held
lon: -71.365132215
lat: 42.845034165
eave_height_m: 6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000281
sculpt: sculpt.py
anchor:
  lon: -71.365132215
  lat: 42.845034165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000f9dfa52f5fd751c0ec072b04286c4540e1e2f2695fd751c0e5fc039b296c45409b9b25b75cd751c065afd2382f6c4540314a2b195bd751c078c4d78d2d6c4540b5d5f6c058d751c02815e86e326c4540612d88925ad751c04ae5924f346c45408f3523835cd751c005e91846306c45400c23bda85dd751c0e711ed74316c4540179a907b5fd751c0a77686a92d6c4540882760e05ed751c09c864d092d6c45403423cd6960d751c02c1f93d6296c4540582a5e1b60d751c0f2b0f5b1276c4540526a8a5b60d751c0927aaa9e276c4540f3c011ee5fd751c005fa449e246c4540334e435461d751c0dcf06030246c45404b06dbe360d751c0ae78341f216c45404de438a65dd751c0d739611d226c454005a8041f5ed751c09fd2776d256c4540e7d374875ed751c0f3a2c04c256c45400bc160ed5ed751c0e0fd4c18286c4540f9dfa52f5fd751c0ec072b04286c4540
  bbox:
  - -71.3653155
  - 42.8447608
  - -71.3647921
  - 42.8453464
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-9): assumptive 675m2 connected house-wing-shed-carriage-barn
  complex footprint 13m, identity_held merged; house-to-wing junction disconnect notch
  (JUDGE, mean 3.20 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-9): assumptive 675m2 connected
    house-wing-shed-carriage-barn complex footprint 13m, identity_held merged; house-to-wing
    junction disconnect notch (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000281 — Young, Gen. Mason J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: assumptive identity_held connected-complex.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1802 William Boyd/Young connected farm: 2-story rectangular wood-frame clapboard house ~30x40ft granite foundation asphalt gable central brick chimney ridge, south 5-bay facade central door gable portico Tuscan columns, 6/6 windows moulded caps/classical cornice, west 2 windows/floor east 3 deep porch, attic 12/6 gable windows; north 2-story wing 15x25ft, woodsheds, 1.5-story carriage house 40x23ft, dairy barn 60x35ft clapboard/asphalt double doors transoms, hen house. Photo south front viewed.

## Match decision

Chosen 1cbd171d 675m2 dist13m score27 nearest, outline is connected house-wing-shed-carriage-barn complex north of Young Rd point; no other candidate within 210m. Assumptive identity_held (<=25m, road/address convergence, complex merged).
Anchor = footprint ring vertex-mean (-71.365132215, 42.845034165), never the NRHP point (-71.36497447099998, 42.84470939300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -34.9deg, 30x71m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 6 m / total 8.5 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): House re-axed onto diagonal southern footprint lobe (prism corners from outline, ridge parallel to 5-bay front, portico/steps on diagonal); barn clipped to u-4.4..6.6/v19-39 lobe, carriage house to west lobe, wing/sheds clipped; wing fenestrated both faces, east porch elevation windowed.

## Judge reviews

# Judge review — 86000281 Young, Gen. Mason J., House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 3/3/3/4/2 = 3.00
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Main-house and barn blocks spill outside the footprint: the southern house lobe is diagonal to the model frame and the barn block is too wide/long; re-axis the house and clip blocks to the outline.
footprintProblem: complex

Connected-farm components are all attempted: 5-bay 2-story house with portico/central chimney, north wing, shed, and long barn with wagon doors.
Geometry check against the outline shows the rectangular main block rotated off the diagonal southern lobe and the barn extending west/south of its footprint lobe.
East full-depth porch, wing fenestration and distinct carriage house/hen house are missing; several elevations blank.
White clapboard and dark asphalt roofs match the photo; heights plausible.
Identity assumptive (13 m, score 27, connected complex merged in one footprint).

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Reconnect the house-to-wing junction (re-axing left a disconnect notch), add the portico roof and east porch, and shrink the 16.5x10.8 m house toward the documented 30x40 ft.
footprintProblem: complex
Improvement vs prior 3.00: house re-axed onto the diagonal southern lobe, barn/carriage clipped to their lobes, wing fenestrated both faces; footprint spill largely cured.
Partial regression: connected farm now reads disconnected at the house/wing corner and portico columns carry no roof. Window rhythm regular; hen house still missing, identity assumptive.
