---
nrhp_ref: '76001556'
name: Oklahoma Presbyterian College
state: oklahoma
county: bryan
city: Durant
address: 601 N. 16th St.
gers_id: b0b522df-d1e2-480b-b2aa-18f9f7f2bae1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.39336725
lat: 34.0001159
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001556
sculpt: sculpt.py
anchor:
  lon: -96.39336725
  lat: 34.0001159
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d2fe07582b1958c01421753bfbff4040c0c128522b1958c04196aa590c00414006aa35832e1958c09494055d0c004140ada6eb892e1958c0681fd03efbff4040d2fe07582b1958c01421753bfbff4040
  bbox:
  - -96.3934655
  - 33.9998545
  - -96.3932691
  - 34.0003773
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001556 — Oklahoma Presbyterian College

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Oklahoma Presbyterian College main building 1909-10, three-story (basement+2, partial 4th lost to fire) red brick white stone trim, solid 50x160 ft rectangle, massive square false-fronted central section flanked symmetrical wings, faces east, broad rock-faced stair to balconied terrace, dressed stone main doorway/window cornices/corner towers/pilasters; second 1918 building south + walkway not modelled; photos show long 3-story brick block, central projection, regular windows.

## Match decision

Chosen GERS `b0b522df-d1e2-480b-b2aa-18f9f7f2bae1` v1, score 90.0, dist 0.0 m,
area 1038.7 m², sources OpenStreetMap, Microsoft ML Buildings, name Choctaw Nation Chief Gregory E. Pyle Tribal Complex.
point-in-footprint score 90.0 area 1038.7 m2 57.7x18.0 m vs nomination 48.8x15.2 m, name Choctaw Nation complex; main building only, second building flagged not modelled.
Anchor = footprint ring vertex-mean (-96.39336725, 34.0001159), never the NRHP point
(-96.39346108099994, 34.00004660900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 57.7×18.0 m block (centre offset 0.0,-0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 11.2 m / total 12.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): massive false front, rock stair/terrace, corner towers/pilasters, deeper brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 76001556 Oklahoma Presbyterian College
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: footprint 57.7x18m/1039m2 vs 50x160ft rectangle; massive false-fronted central section, rock-faced stair/balconied terrace, corner towers/pilasters barely read, red brick pale
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long three-story block with regular windows and central projection suggested, identity point-in named complex, but white stone trim/doorway cornices lost. Second building/walkway unmodelled.
Regression/detail check: Windows regular, no spurious dormers/chimney; central tower/stair silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint 57.7x18m/1039m2 vs 50x160ft rectangle; massive false-fronted central section, rock-faced stair/balconied terrace, corner towers/pilasters barely read, red brick pale
footprintProblem: too-big
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (massive false front, rock stair/terrace, corner towers/pilasters, deeper brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
