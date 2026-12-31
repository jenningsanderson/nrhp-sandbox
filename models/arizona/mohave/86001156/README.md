---
nrhp_ref: '86001156'
name: Little Red School
state: arizona
county: mohave
city: Kingman
address: 219 N. Fourth St.
gers_id: f2b0fc7e-0cd5-4fd3-a0e3-e3cf03d326c9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05335716
lat: 35.19037608
eave_height_m: 6.0
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001156
sculpt: sculpt.py
anchor:
  lon: -114.05335716
  lat: 35.19037608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d6b37b4d6a835cc0dd4598a25c984140d09783456a835cc0dccfce0e5d984140418177f269835cc0d097defe5c9841401d1ec2f869835cc05ac3a0a75c984140b476db8566835cc07e5704ff5b9841407242322e66835cc03ab2f2cb60984140dce918a169835cc0815eb87361984140c4a74aa569835cc0517ef7336198414004d083166d835cc0982abddb61984140b64945636d835cc01844a4a65d984140642310af6b835cc0892d98535d9841406a3f08b76b835cc089a361e75c984140d6b37b4d6a835cc0dd4598a25c984140
  bbox:
  - -114.0535515
  - 35.1903075
  - -114.0531116
  - 35.1904864
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001156 — Little Red School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1896 Little Red School, Queen Anne, 1.5 stories 60x50ft, brick on cut-stone foundation, truncated pyramidal composition-shingle roof boxed eaves, double-hung discrete and round-arched windows, central round-arched double door, central porch with 2nd-story pyramidal-roofed open bell tower, sill-height belt course, single gable dormers either side of bell tower; only surviving pre-1900 school building in Kingman (inventory pp.1-2, photo W). Text not digitized.

## Match decision

Chosen GERS `f2b0fc7e-0cd5-4fd3-a0e3-e3cf03d326c9` v2, score 39.3, dist 0.7 m,
area 600.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score39.3 d0.7m area600.4 named Kingman Municipal Court; footprint 38.5x16.6 merged with later court addition, model historic 60x50ft block only, identity_held merged/too-big.
Anchor = footprint ring vertex-mean (-114.05335716, 35.19037608), never the NRHP point
(-114.05313466399997, 35.19030161400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×15.2 m block on footprint axes (u at -96.6°,
   front at +v), pyramid roof, 2 floor(s), eave 6.0 m / total 9.2 m.
2. Openings/features: front bays [0.18, 0.35, 0.65, 0.82], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (belltower), documented features in sculpt.py Stage 3,
   foundation band; wall texture brick, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): red brick, open central bell tower with arches on three sides, enlarged pyramidal roof/finial, belt course, arched double door. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001156 Little Red School

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001156-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Defining central 2nd-story pyramidal-roofed open bell tower absent; brick reads tan, not red; footprint merged with court addition
footprintProblem: merged

## Critique
1896 Queen Anne school, 60x50ft, brick, truncated pyramidal roof, round-arched windows/double door, bell tower over central porch, gable dormers. Render pyramid+arched openings present but no bell tower, dormers weak, colour wrong.

## Regression / detail check
Openings regular; silhouette missing bell tower (statue-vs-spire class error); dormers crude.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001156-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Merged footprint with court addition; brick still reads tan, not red
footprintProblem: merged

### Critique
Open central bell tower with arches, pyramidal cap/finial, belt course and arched double door now present, fixing defining silhouette absence. Tower arches read black/bowtie, dormers weak, wall colour wrong for Little Red School.

### Regression / detail check
Bell tower is correct silhouette detail (not spire); openings regular, no complexity beyond evidence.
