---
nrhp_ref: '97000787'
name: War Memorial Building
state: west-virginia
county: wetzel
city: New Martinsville
address: 501 N. Main St.
gers_id: 9965f2ef-b644-4a98-ac25-dcbb43d15cce
overture_version: 2
status: finished
held_reason: null
lon: -80.864512675
lat: 39.645200599999995
eave_height_m: 8.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000787
anchor:
  lon: -80.864512675
  lat: 39.645200599999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006fc273a5543754c008f2a26593d24340a13b7771513754c0681481a092d243407d2079e7503754c017efc7ed97d243407c2b1213543754c08e4d3cb198d2434005b3f803543754c00b838d4699d24340927b1574563754c01c78b5dc99d243404a84fc22573754c0f053b02193d243408d3743bb543754c008de358d92d243406fc273a5543754c008f2a26593d24340
  bbox:
  - -80.8646934
  - 39.6450974
  - -80.864313
  - 39.6453205
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000787 — War Memorial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).
Render in `render.png`.
Stage 5 fix round (WV3b HELD): re-planned as a symmetrical front block (centre paired doors, one paired transomed window and one star-muntin ribbon each side, elongated three-sash centre window) with the T step at the rear ballroom, keeping footprint extents; grand steps/terrace land on the concrete lower level with paired lower doors in the facade plane, brick panels with limestone corner squares added; thin light flat roof behind parapet, enlarged plane-spotter shed, ballroom fanlight windows on side elevations. `rounds/stage-5.gltf` = `candidate.gltf`, pending re-judge.

## Evidence

1929 War Memorial Building, 501 N Main St: two-story buff wire-brick Neoclassical, elevated first floor with grand steps to centre paired doors, limestone entry molding inscribed WAR MEMORIAL (lettering not modelled), paired windows with multi-light transoms each side, second-floor elongated centre window of three small sash with ribbon windows with star muntins each side, brick panels with limestone corner squares, corbelled/dentilled cornice, concrete lower level with paired doors each side of steps, slight T plan stepping back to ballroom with large Neoclassical fanlight windows, WWII plane-spotter shed on roof. Photo 1 viewed: buff brick front, centre entry/steps, ribbon windows, flat parapet, small roof shed.

## Match decision

Top candidate score 55.6, Overture name exactly 'War Memorial Building', 600 m2 T-plan 29.7x23.0 m, dist 9.4 m, margin 32. Identity verified vs 501 N Main address/name; no merge.
Anchor = footprint ring vertex-mean (-80.864512675, 39.645200599999995),
never the NRHP point [-80.86439430199994, 39.64501979600004]. Footprint 600.1 m2,
dist 9.4 m, score 55.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'War Memorial Building'. Second candidate: cf900aa2 score 23.2 area 56.6 name None.
Confidence: high. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.8 m, total 10.4 m. Eave 8.8 m / total 10.4 m (roof shed) from elevated first floor + two stories in Section 7/photo; Overture height 5.49 m is a low ML estimate, not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 97000787 War Memorial Building

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-wv3 (1929 two-story buff wire-brick Neoclassical, elevated first floor with grand steps to centre paired doors, limestone entry molding inscribed WAR MEMORIAL, paired windows with multi-light transoms each side, second-floor elongated centre window of three small sash with ribbon windows with star muntins each side, brick panels with limestone corner squares, corbelled/dentilled cornice, concrete lower level with paired doors each side of steps, slight T plan stepping back to ballroom with large Neoclassical fanlight windows, WWII plane-spotter shed on roof); photo 97000787-01 front; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Two-storey flat-parapet block and roof shed present, but the model is two side-by-side rectangles with a stepped, asymmetric front rather than a symmetrical front block stepping back in a slight T to the ballroom; dark roof slabs read pitched/heavy and the plinth slab protrudes as a terrace. |
| Openings/bays | 2.5 | Entry, paired/ribbon windows and rear fanlight arches present in kind, but duplicated across both front sections (five lower groups, ribbons on the protruding ballroom face), so the photo's strict symmetry — one paired window and one ribbon each side of centre — is lost; star muntins/transom divisions absent. |
| Features | 3.0 | Grand steps, limestone entry molding (lettering unmodelled, noted), cornice/watertable bands, brackets and plane-spotter shed present; shed is tiny and sunken at roof centre, brick panels/limestone corner squares absent, lower-level doors sit on the detached plinth face. |
| Materials/color | 3.5 | Buff brick and pale limestone/concrete trim correct family; roof too dark for urethane-foam flat roof, brick panels do not read. |
| Footprint fit | 3.5 | Exact Overture name, 600 m2, 29.7x23.0 m extents and union area match; rectangular volumes approximate the T outline but rotate the step to the front facade instead of the rear ballroom. |

Final scores: 2.5/2.5/3.0/3.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Front facade symmetry is broken by the stepped two-rectangle plan — entrance off-centre, paired/ribbon windows duplicated on a protruding section — against the rigorously symmetrical Neoclassical front in the photo.

Specific fix instructions:
- Re-plan as a symmetrical front block (centre paired doors, one paired transomed window and one star-muntin ribbon each side, elongated three-sash centre window above) with the T step at the rear ballroom, keeping the 600 m2 footprint extents.
- Land grand steps/terrace on the concrete lower level with paired lower doors flanking them in the same facade plane; add brick panels with limestone corner squares.
- Thin/lighten flat roof behind parapet, enlarge/position the plane-spotter shed per photo, and give ballroom windows fanlight transoms on the side elevations.
- Regression/detail pass: openings regular within sections but duplicated across the step — that duplication is the defect; silhouette flat parapet/shed correct in kind, no spire-type error. No prior judged round.

footprintProblem: none

## Re-judge (stage 5, independent)
Evidence re-checked: cache-wv3 nomination/photo 97000787-01, README stage-5 note, sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf). Symmetrical front block (centre paired doors, one paired transomed window and one star-muntin ribbon each side, elongated three-sash centre window) with T step at the rear ballroom, grand steps/terrace landing on the concrete lower level with paired lower doors in the facade plane, brick panels with limestone corner squares, thin light flat roof behind parapet, enlarged plane-spotter shed, and ballroom fanlight windows all present; regression check: front symmetry restored without duplicated sections, flat-parapet/shed silhouette correct, no spire-type error.
Scores: Massing/roof 3.5, Openings/bays 3.5, Features 3.5, Materials/color 3.5, Footprint fit 3.5.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Front detail (star muntins, brick panels, WAR MEMORIAL lettering unmodelled) remains coarse and the render angle obscures the restored symmetrical facade.
footprintProblem: none
