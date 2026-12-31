---
nrhp_ref: '79002607'
name: Wyoming County Courthouse and Jail
state: west-virginia
county: wyoming
city: Pineville
address: Main St.
gers_id: f3d687de-e838-4c50-b0c1-b0931c809f85
overture_version: 2
status: finished
held_reason: null
lon: -81.538036625
lat: 37.583945783333334
eave_height_m: 10.0
total_height_m: 18.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002607
anchor:
  lon: -81.538036625
  lat: 37.583945783333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a2e6502b716254c0d252793bc2ca424054feb5bc726254c0fc7502f5c1ca4240e3005537726254c035a7dc8ebaca424097f6178b706254c089015cdabaca4240bb42c472706254c0956d9681b9ca4240f2eec8586d6254c0ad67ad0dbaca424021a177746d6254c0ed22f197bbca424064c7eb666b6254c076340ef5bbca42401686c8e96b6254c02593533bc3ca4240b0e595eb6d6254c0c600e4dfc2ca4240eba122f36d6254c09c0b6d4ac3ca42403dc21f34716254c0de14a0b7c2ca4240a2e6502b716254c0d252793bc2ca4240
  bbox:
  - -81.538253
  - 37.5837862
  - -81.5378053
  - 37.5840848
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002607 — Wyoming County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).
Render in `render.png`.
Stage 5 fix round (WV3b HELD): Jail explicitly scoped out — separate footprint/GERS, not modelled here and footprints not merged (a Jail model belongs in its own directory); invented third front tier removed (tall 12/12 courtroom windows are the centre second floor), eleven rear and nine side bays restored; portico deepened to documented 24 ft (7.3 m) with heavier Doric columns/pilasters, clock cupola raised/enlarged with three belfry arches per side, flat light wing roofs behind balustrades, west entrance portico and quoins added. `rounds/stage-5.gltf` = `candidate.gltf`, pending re-judge.

## Evidence

1916 Wyoming County Courthouse (and 1929 Jail): temple-form native cut-stone Neoclassical, central block with flanking wings, approx 120 ft front x 54 ft side, two stories, eleven bays front/rear, nine sides, massive 54x24 ft tetrastyle portico with triangular pediment and Roman Doric columns on south front, rock-faced ashlar with dressed quoins/trim, water tables/belt courses, centre block medium-pitch gable roof, wings flat roofs with balustrade, domed clock cupola with belfry of three open arches each side at front ridge, arched transomed first-floor windows, tall 12/12 courtroom windows above. Photos viewed: stone wings with balustrade, central gable block, clock cupola. Jail (94x50 ft, east) is the separate 433 m2 candidate, not modelled.

## Match decision

Top candidate score 35.7, Overture name 'Wyoming County Courthouse' (name-sim 0.85), 1030 m2, width 37.0 m = 121 ft matching nomination 120 ft front, portico protrusion on south in footprint. Second candidate score 33.7 / 433 m2 is the Jail (94x50 ft = 437 m2) 6.3 m away - close margin explained: complex split into two footprints, this is the courthouse. Identity verified, not merged.
Anchor = footprint ring vertex-mean (-81.538036625, 37.583945783333334),
never the NRHP point [-81.53757783999998, 37.58382594400007]. Footprint 1030.0 m2,
dist 25.4 m, score 35.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Wyoming County Courthouse'. Second candidate: 0ffdb8ae score 33.7 area 433.1 name None.
Confidence: high (jail flagged separate). Footprint problem: none - jail separate footprint, not modelled.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.0 m, total 18.4 m. Wing eave 7.6 m, centre eave 10.0 m, ridge 13.6 m, total 18.4 m (clock cupola) from two stories + portico/cupola in Section 7/photos; Overture height 8.25 m consistent with wing eave, not total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 79002607 Wyoming County Courthouse and Jail

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-wv3 (1916 temple-form native cut-stone Neoclassical courthouse, central block with flanking wings, c.120 ft front x 54 ft side, two stories, eleven bays front/rear, nine-bay sides, massive 54x24 ft tetrastyle portico with triangular pediment and Roman Doric columns, rock-faced ashlar with dressed quoins/trim, water tables/belt courses, centre medium-pitch gable roof, flat wing roofs with balustrade, domed clock cupola with three-arch belfry at front ridge, arched transomed first-floor windows, tall 12/12 courtroom windows above, smaller west entrance portico, one brick chimney; 1929 Jail 94x50 ft L-shaped, three stories, eleven-bay front, east of courthouse); photos 79002607-1/-3/-5; render.png and sculpt.py inspected (geometry not edited). Jail is a separate footprint and is not modelled.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Central gable block, lower wings and portico present, but centre roof reads as a heavy pyramid mass, wing roofs read as dark sloped slabs rather than flat roofs behind balustrades, and the Jail half of the listed complex is absent. |
| Openings/bays | 3.0 | Eleven-bay arched front present, but a second-floor sash row plus a separate courtroom row stacks three window tiers on the centre front (courtroom 12/12s are the second floor); rear has eight bays not eleven, sides eight not nine. |
| Features | 3.0 | Tetrastyle columns, pediment, balustrade rails, belt/water-table bands, chimney and clock/belfry present; portico is shallow (c.4.6 m vs documented 24 ft/7.3 m) with thin columns and a tent-like pediment, cupola is small and sunken into the pediment/ridge, west entrance portico and dressed quoins absent. |
| Materials/color | 3.5 | Rock-faced ashlar tone and stone trim correct family; portico/pediment trim too pale and roof slabs too dark against photos. |
| Footprint fit | 4.0 | Overture name matches, 1030 m2, 37.0 m width = 121 ft against documented 120 ft front, portico protrusion in outline; second candidate is the separate Jail footprint, correctly not merged. |

Final scores: 3.0/3.0/3.0/3.5/4.0 = 3.30
Verdict: HELD
Largest discrepancy: The listed complex is half-modelled (Jail absent) and the courthouse centre front stacks an invented third window tier while rear/side bay counts fall short of the documented eleven/nine.

Specific fix instructions:
- Model the Jail on its separate footprint (94x50 ft L-plan, three stories, flat parapet roof, eleven-bay front, semielliptical frontispiece) or explicitly scope/flag the omission in the model package; do not merge footprints.
- Remove the duplicated centre-front tier: tall 12/12 courtroom windows are the second floor; restore eleven rear bays and nine side bays.
- Deepen portico to 7.3 m with heavier Doric columns and a proper triangular pediment; raise/enlarge clock cupola with three open belfry arches per side clear of the ridge; flatten/lighten wing roofs behind balustrades; add west entrance portico and quoins.
- Regression/detail pass: front bay rhythm regular, no irregular-window regression; silhouette error is sunken cupola/shallow portico, not a spire/statue substitution. No prior judged round.

footprintProblem: none

## Re-judge (stage 5, independent)
Evidence re-checked: cache-wv3 nomination/photos 79002607-1/-3/-5, README stage-5 note, sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf). Jail explicitly scoped out as a separate footprint/GERS (not merged, own directory owed); invented third front tier removed, eleven rear and nine side bays restored, portico deepened to documented 24 ft with heavier Doric columns/pilasters, clock cupola raised with three belfry arches per side, flat light wing roofs behind balustrades, west entrance portico and quoins present; regression check: bay rhythm regular, cupola/portico silhouette correct, no spire/statue substitution.
Scores: Massing/roof 3.5, Openings/bays 4.0, Features 3.5, Materials/color 3.5, Footprint fit 4.0.
Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: The Jail half of the listed complex is still absent from this candidate, explicitly scoped to its own separate-footprint model; within the courthouse, the pale pediment/cupola remain coarse.
footprintProblem: none
