---
nrhp_ref: '82001621'
name: Stinson-Flake House
state: arizona
county: navajo
city: Snowflake
address: Freeman Ave and Stinson St.
gers_id: f59e5f36-f446-4fc4-9b35-9de953501191
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest 9.6m, footprint merged
lon: -110.07783785
lat: 34.51092535
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001621
sculpt: sculpt.py
anchor:
  lon: -110.07783785
  lat: 34.51092535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001bcddb22fa845bc02f4734266941414061b8848dfc845bc0f4d25e8e68414140553b7947fc845bc02b966c8665414140bba761aefb845bc055432cac65414140bb624678fb845bc038ee395563414140da6a20a7f9845bc0b5f578c6634141401bcddb22fa845bc02f47342669414140
  bbox:
  - -110.0779146
  - 34.5108439
  - -110.0777376
  - 34.5110214
publishable: false
footprint_problem: merged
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
    iteration continues; identity assumptive nearest 9.6m, footprint merged
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001621 — Stinson-Flake House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Single-story adobe house 58x33ft, weatherboard siding c.1900, two rectangular wings each gable roof + central intersecting pitched roof, boxed eaves/brackets, single central chimney south wing, shed porch, 2/2 windows (orig 6/6), gable-end windows. Photo W/S viewed: long low gabled form.

## Match decision

Chosen GERS `f59e5f36-f446-4fc4-9b35-9de953501191` v2, score 30.4, dist 9.6 m,
area 223.5 m², sources OpenStreetMap, Microsoft ML Buildings. score30.4 dist9.6m area223.5, nearest <=25m at Freeman/Stinson, assumptive, margin 17.1; footprint 16.2x19.6m irregular/merged vs 17.7x10m nomination, main form modelled as subset.
Anchor = footprint ring vertex-mean (-110.07783785, 34.51092535), never the NRHP point
(-110.07763511099995, 34.51087746400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2×19.6 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): all openings moved from the irregular-footprint bbox frame onto the modelled 16x10.4 m subset walls, wing roofs lowered below a distinct central intersecting roof, shed porch given a sloped roof and deck, gable-end windows added. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 4.2 m / total 7.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001621 Stinson-Flake House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/1/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: windows float detached off the walls (placed on full irregular-footprint bbox segments) and the two-wing/central intersecting roofs read as a messy single mass
footprintProblem: merged

## Critique
Long low single-story weatherboard form with two gabled wings, central intersecting pitched roof, shed porch and central chimney is attempted, matching the 58x33 ft description in intent. In the render openings are detached in space, roof intersections are incoherent, and the irregular merged 223.5 m2 footprint (16.2x19.6 m vs 17.7x10 m nomination) means the modelled subset does not fit the footprint. Match assumptive nearest.

## Regression / detail check
Window rhythm coded but detached; silhouette wing roofs present but merged/messy; chimney/porch present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: irregular merged footprint subset does not fill footprint and two-wing/central intersecting roofs still read as a messy single mass
footprintProblem: merged

### Critique
Long low weatherboard form, shed porch with sloped roof/deck, central chimney and gable-end windows present; openings on subset walls.

### Regression / detail check
Detached-window regression fixed vs stage-3; roof junctions remain incoherent, window rhythm regular, chimney single as documented.
