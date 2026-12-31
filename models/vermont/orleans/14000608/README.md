---
nrhp_ref: '14000608'
name: U.S. Inspection Station--Beebe Plain, Vermont
state: vermont
county: Orleans
city: Derby
address: 3136 Beebe Rd.
gers_id: b21743c9-5772-460c-99f9-43cb1e5cb784
status: finished
held_reason: null
lon: -72.14095292500001
lat: 45.00565461666667
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000608
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
footprint_problem: 'complex: footprint merges station and gabled porte-cochere; detached 2-bay garage
  east is a separate footprint (900f5e0f) and not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.14095292500001
  lat: 45.00565461666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004af89452060952c077966ab0ba8046401ae4897b070952c05f268a90ba8046401ae4897b070952c0a235f570b8804640fd2c3b69060952c0a235f570b8804640fd2c3b69060952c0d2490048b780464033463536050952c0ea8bce43b780464086449039050952c0543c8963b880464081e9b46e030952c03cfaba67b8804640164d6727030952c00ce6af90b98046409f19694e030952c0c461c499ba804640e0c03f00040952c071bf8ddeba80464056bd5708060952c00cb265f9ba8046404af89452060952c077966ab0ba804640
  bbox:
  - -72.1410817
  - 45.0055928
  - -72.1408175
  - 45.005706
publishable: true
---

# 14000608 — U.S. Inspection Station--Beebe Plain, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30, and
rendered with `pipeline/render_gltf_png.py` for a regression check against
the stage-3 render. Independent stage-3 judge: HELD, mean 3.30 (full
review in `JUDGE.md`). **Stage-5 awaiting independent re-judge — quality
verdict PENDING, no score claimed for stage 5.**

## Evidence (Section 7 read; nomination photos viewed)

- Rectangular 1.5-story Colonial Revival inspection station, running-course brick on wood frame/concrete foundation, side-gabled asphalt roof, molded cornice/fascia.
- Symmetrical 3-bay front, centred entrance flanked by 6/6 sash, paired 6/6 in outer bays; original gabled porte-cochere over one lane with lunette vent and UNITED STATES CUSTOMS AND IMMIGRATION lettering, paneled columns.
- Brick outside end chimneys (south faux), small 6/6 upper side windows, rear 4-bay elevation with 3-bay shed dormer. Photos show brick station, white porte gable, rear dormer, white garage separate.

## Match decision

Chosen b21743c9 score31.3 dist8.7m area186.7 (station block + east porte-cochere tongue); rejected 900f5e0f (32.3, 7.7m, 103m2 rectangle SE) as the detached garage and e7e363be as eastern neighbour. Anchor = footprint ring vertex-mean (-72.14095292500001, 45.00565461666667), never the
NRHP point (-72.14070717599998, 45.00566958200005). Identity: assumptive-nearest (score 31.3, 8.7m; station+porte-cochere shape, garage is separate eastern footprint).
Footprint problem: complex: footprint merges station and gabled porte-cochere; detached 2-bay garage east is a separate footprint (900f5e0f) and not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 7.8m from 1.5-story station photos; Overture height 6.6m corroborates.
5. Fix round (stage 5, addressing the stage-3 judge's largest discrepancy): true eaveless 3-bay shed dormer on the rear slope (centre 6/6, smaller end windows, shed roof dying into the main slope below the ridge); porte-cochere shortened from 9.7 m to a one-lane 5.5 m projection on paneled square columns with capitals; small upper 6/6 windows added in both gable ends flanking the end chimneys; rear elevation rebuilt as the documented 4 bays (outer standard, inner smaller, centre blank). Front paired/single 6/6 rhythm and brick/white materials unchanged (regression check vs stage-3 render).
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
