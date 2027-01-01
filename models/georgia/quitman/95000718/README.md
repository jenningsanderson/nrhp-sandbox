---
nrhp_ref: '95000718'
name: Quitman County Courthouse and Old Jail
state: georgia
county: quitman
city: Georgetown
address: Main St.
gers_id: 049e3fe5-4d68-4abd-9d5f-bf0f3f8ef210
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -85.10927176
lat: 31.88576211
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000718.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000718.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000718
sculpt: sculpt.py
anchor:
  lon: -85.10927176
  lat: 31.88576211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000258392b8fd4655c0cac2d7d7bae23f4002b3e7d7fb4655c0065152bbbae23f40a37c9cc4fb4655c0e6ecf88ac9e23f408aa7c3affd4655c0ab5e7ea7c9e23f407265f5b3fd4655c0e8548db9c6e23f40646314ba014755c0c436f3f5c6e23f40be7d67c5014755c057fb8568bee23f4019761893fe4655c09f93de37bee23f4042f5c594fe4655c0ab2d2b03bde23f409ce4a2b5fd4655c05e34bff5bce23f40258392b8fd4655c0cac2d7d7bae23f40
  bbox:
  - -85.1094831
  - 31.8856618
  - -85.1091167
  - 31.8858895
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7ea453e9-37c2-4583-896e-1bcd7c5c23ed
  judge_agent: af25f5ea-612d-480f-9311-b79bd9ebb779
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000718 — Quitman County Courthouse and Old Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge. Stage-3 judge (JUDGE.md): 2.60 HELD, largest discrepancy: 1986 rear addition modelled as huge 23×15 m mass vs 'small concrete block addition'.

## Evidence

1939 Quitman County Courthouse (with previously-listed 1891 Old Jail, modelled under 81000200; this model is the courthouse only): one-story Stripped Classical brick building, wood-shingled hipped roof over main block with four brick chimneys, flat-roofed side wings, limestone beltcourse around main block, limestone entrance surrounds/pilasters with bas-relief Ionic capitals, double wood-and-glass doors flanked by 8/8/8 windows recessed in limestone, other windows 8/8 double-hung (courtroom windows with 4-light transoms), concrete/brick foundation, 1986 concrete-block rear records addition, 'COUNTY COURT HOUSE' frieze lettering (Photo 2). Photos 1-3 viewed; front faces east to Main St.

## Match decision

Chosen score 90.0 point-in-footprint, dist 0.0 m, area 620.7 m2, margin 60.4 over north neighbour; outline = east main/wings strip (25.2 m N-S) + west rear-addition protrusion, matching text. Identity confidence high. Old Jail is a separate footprint NE of the courthouse (see 81000200, stage-5 re-rooted to merged outline 665d0a2c subset, awaiting re-judge); not double-sculpted here.
Chosen GERS `049e3fe5-4d68-4abd-9d5f-bf0f3f8ef210` v4, score 90.0, dist 0.0 m,
area 620.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-85.10927176, 31.88576211), never the NRHP point
(-85.10913719599995, 31.885875379000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses/roof/towers as documented (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/cupola/spire/signage as documented;
   lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): rear addition reduced to a small low 8×6 m, 3.6 m-high mass against the main block; the rest of the west footprint protrusion is merged/oversize in Overture and deliberately not filled (footprintProblem: too-big); entrance 8/8/8 windows enlarged.
   Regression check vs stage-3: change is targeted at the discrepancy only; window/bay regularity preserved, no complexity without evidence.

Eave 5.4 m / total 8.4 m from one-story tall-courtroom form + photo proportion; Overture height 4.92 m close to wing eave.
Gaps/inference: Main-block vs wing break along the N-S strip inferred from Photo 1; rear addition modelled small per text, remaining west footprint protrusion merged/oversize and not filled (footprintProblem: too-big); lettering shown as frieze band only; wood shingle colour inferred from B/W photos.

## Judge reviews

# Judge review - 95000718 (Georgia j-ga1, independent judge, local only)

Scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 1986 rear records addition is modelled as a huge 23x15 m flat-roofed mass dominating the courthouse, contradicting 'small concrete block addition at the rear'
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga1 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Courthouse identity is secure (point-in-footprint, score 90) and east front with limestone pilasters/frieze band, double door flanked by large windows, flat side wings, hipped main roof and four chimneys reads against Photos 1-2. But the footprint's west protrusion is filled at full height as the rear addition, making a mass larger than the main block; Section 7 calls that addition small, so the protrusion is likely merged/oversize in Overture and should not be sculpted as a solid dominant block. Entrance windows should be larger 8/8/8 recessed units, lettering is only a band (acceptable, flagged), beltcourse is main-block only.
Regression/detail check: window rhythm regular; chimneys four as documented, no dormers/signage geometry invented beyond frieze band. Reduce/lower rear addition mass and enlarge entrance glazing.

## Re-judge (Georgia rj-ga1, separate independent judge, local only)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: main block and side wings read as similar flat slabs with oversized chimneys, so the hipped main roof and limestone entrance hierarchy of Photos 1-2 remain weak; the stage-5 small low rear addition itself landed
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Re-read Section 7, viewed cache-ga1 Photos 1-2 and fresh stage-5 render vs stage-3; candidate.gltf = rounds/stage-5.gltf. Identity secure (point-in-footprint, score 90); east front, pilasters/frieze band, enlarged entrance windows, beltcourse and four chimneys present, lettering band only. West footprint protrusion is deliberately unfilled beyond the small 1986 addition because Section 7 calls it small, so the Overture outline remains too-big/merged relative to the modelled building.
Regression/detail check: window rhythm regular, four chimneys as documented but overscaled, no dormers/signage geometry invented; rear-mass reduction is a clear improvement with no added complexity. Sculpt.py not edited.
