---
nrhp_ref: '94000200'
name: Tate County Courthouse
state: mississippi
county: tate
city: Senatobia
address: 201 S. Ward St.
gers_id: 18938604-639c-4f46-b1f7-1e9839e4dc77
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.9660689
lat: 34.6168061
eave_height_m: 9.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000200
sculpt: sculpt.py
anchor:
  lon: -89.9660689
  lat: 34.6168061
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000006efb1ef5d77d56c07a17efc7ed4e4140fd70ebc9d77d56c0163e117aec4e4140ff9600fcd37d56c02114a5ceed4e4140a593b602d47d56c098bad001ee4e4140198cb6cfcf7d56c0a3be767aef4e41409060f426d07d56c0a82dbf1df24e414013faf433d07d56c06cfb6882f24e414089b72979d07d56c059709a99f44e4140845c4eaece7d56c06560d339f54e4140fb1983f3ce7d56c0bd152e50f74e41406c8dad0ccf7d56c0c9337914f84e4140e361eb63cf7d56c00f643db5fa4e4140dcacb0cfd27d56c0457d3782f94e4140765a6db4d27d56c0ec6580b0f84e4140f9911106d47d56c0f2e0383af84e4140f37519fed37d56c0abbea9fef74e41407be35aa3d47d56c08d1bc8c4f74e4140ed4218e4d37d56c090bddefdf14e414093509f89d57d56c03d073b6af14e414015a2e826d67d56c04128942af64e4140614ac917d97d56c01d6c5622f54e414056cdbdd1d87d56c0607bc102f34e414020ff16aed87d56c084f57f0ef34e414038ceb74fd87d56c04aa18735f04e4140b590db8ad87d56c0c1eb8e20f04e4140e5b8533ad87d56c09e639bafed4e41406efb1ef5d77d56c07a17efc7ed4e4140
  bbox:
  - -89.9663753
  - 34.6165917
  - -89.9657398
  - 34.617026
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000200 — Tate County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; text not digitized, footprint includes additions. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1875-76 Romanesque/Italian Gothic courthouse (James B. Cook; 1904 addition), 2-story painted brick, faces east, central tower projecting slightly a full story above main roofs with arched entrance 1st, rose/wheel window 2nd, 3 arched louvered openings 3rd, corbel table, convex mansard/pyramidal steep roof + stacked spire/finial; round-arch windows both floors, battered tiered corner buttresses, jerkinhead gable roofs, fish-scale stamped metal shingles, limestone trim. Nomination Text PDF is photo set only (text NOT digitized); 21 photos + captions viewed, web sources SAH Archipedia/courthouses.co for dates/architect.

## Match decision

18938604 score 115.0 point-in-footprint, named 'Tate County Courthouse'; outline 58.2x48.0 m / 1534 m2 includes 1904/1975/1999 additions, historic main block + tower modeled with simplified rear addition blocks, anchor unverified. Chosen GERS `18938604-639c-4f46-b1f7-1e9839e4dc77` v3 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 1534 m2). Anchor is the
footprint ring vertex-mean (-89.9660689, 34.6168061),
verified: false.

## Model

Frame u 28 m at -90 deg, v depth 20 m, principal facade
at +v. Eave 9.0 m, total 12.0 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.93, 0.92, 0.88, 1],
roof [0.42, 0.48, 0.46, 1], accent [0.8, 0.76, 0.68, 1], texture brick.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: tower roof/spire attached and stacked (mansard-pyramidal roof, octagonal spire base, cone, finial; total height corrected); jerkinhead gables + front gablets replacing hip slab; rose window, 3 arched louvered openings, corbel table; round-arch windows both floors, battered tiered buttresses, limestone trim; historic block separated from lower rear additions. Text not digitized — photos/captions only, flagged. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 94000200 Tate County Courthouse (Tate County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/3/2/3/2 = 2.50
Verdict: HELD
Largest discrepancy: CRITICAL: spire/finial floats detached above tower pyramidal roof, total 20.6 m vs 12 m main; main roof low hip slab vs jerkinhead gables/fish-scale shingles. Text not digitized (photos/captions only); footprint 1534 m2 includes additions.
footprintProblem: too-big

## Fixes required
1. Attach convex mansard/pyramidal tower roof + stacked spire to tower; rose window, 3 arched louvered openings, corbel table.
2. Jerkinhead gables, round-arch windows both floors, battered tiered corner buttresses, limestone trim; separate historic block from rear additions.

## Regression / detail pass
Arched openings regular; spire-vs-finial detail fails (detached). Stage tris 70/1398/1714, candidate=stage-3.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Footprint 1534 m2 includes additions capping fit (text not digitized, photos/captions only); spire now attached/stacked with rose window, arched louvered openings and jerkinhead gables, but tower/spire remains short vs photo and main roof a broad green slab.
footprintProblem: too-big

Regression / detail pass: No regression: round-arch openings regular both floors, battered buttresses/limestone trim present; spire-vs-finial now correct.
