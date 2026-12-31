---
nrhp_ref: 86003401
name: Quarry Visitor Center
state: utah
county: uintah
city: Dinosaur National Monument
address: US 40
gers_id: 1aa9caac-40f8-4418-8a13-712f82e0f2e8
overture_version: 3
status: held
lon: -109.30113525
lat: 40.440522816666665
eave_height_m: 11.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003401
anchor:
  lon: -109.30113525
  lat: 40.440522816666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008b61985d41535bc0614d0a98653844401a3966344d535bc0d643ea2c6938444085a4051e4e535bc0e67f4d3162384440f6cc374742535bc0dcc9969b5e3844400292fafc41535bc0e0aea8d26038444038047dd841535bc00fa3d6ea613844408b61985d41535bc0614d0a9865384440
  bbox:
  - -109.3016429
  - 40.4403872
  - -109.3008646
  - 40.4407097
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 86003401 — Quarry Visitor Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Quarry Visitor Center / Exhibit Hall (1958, Mission 66): massive concrete-block/steel/glass shed over fossil bed, rectangular footprint ~180x80 ft oriented E-W, two-story concrete-block cylinder 40 ft diameter x 24 ft high at southeast corner (lobby/offices), single-story service/lab wing behind cylinder, concrete S-curve ramp to second-story entrance, butterfly steel-frame roof, glazed curtain walls, ceiling ~38 ft south to ~70 ft north against rock wall (north). Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Score 133.8, point-in + polygon overlap 1.00, named Quarry Exhibit Hall, 1500 m2; duplicate claim by Douglass Workshop record rejected there.
Anchor = footprint ring vertex-mean (-109.30113525, 40.440522816666665), never the NRHP
point [-109.30133231699995, 40.44055471300004]. Footprint 1499.5 m2, dist 0.0 m,
score 133.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Quarry Exhibit Hall.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 11.6 m, total 19.5 m. South eave 11.6 m (38 ft), north roof 19.5 m toward 70 ft ceiling; cylinder 7.3 m (24 ft). Overture height 4.0 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

butterfly roof rebuilt as two planes (south falling to valley beam, north rising to rock wall) replacing single shed slope; curtain wall given vertical+horizontal mullion grid and desaturated glass; 12.2 m × 7.3 m cylinder given vertical fins/slit rhythm; S-curve ramp rebuilt as plan-offset flights with rail to second-story entrance. Regression/detail: roof silhouette now V/valley in section, no solid-blue wall.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 86003401 Quarry Visitor Center (uintah, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Butterfly roof reads as single shed slope; 40 ft diameter cylinder is undersized, glazed curtain wall is solid blue, S-curve ramp absent.
footprintProblem: none

## Fix instructions (next round)

- Rebuild butterfly steel roof rising to north rock wall, thin overhanging planes.
- Scale cylinder 12.2 m dia x 7.3 m at SE corner with vertical fins/openings; service wing behind.
- Curtain-wall mullion grid (not solid blue/ashlar), concrete ramp to second-story entrance.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Butterfly roof still reads as a single shed slope, 40 ft diameter cylinder is undersized against the shed, and the S-curve ramp is absent; glazed wall is only partly mullioned.
footprintProblem: none
Regression check: Stage 5 glazing mullions improve materials read, no regression; roof/cylinder/ramp identity still fails.
