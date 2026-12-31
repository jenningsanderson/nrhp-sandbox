---
nrhp_ref: '78000556'
name: Navajo County Courthouse
state: arizona
county: navajo
city: Holbrook
address: Courthouse Sq.
gers_id: 50a7fd19-c522-4b79-b0c7-16670bcefc4b
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.15736683
lat: 34.90342548
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000556
sculpt: sculpt.py
anchor:
  lon: -110.15736683
  lat: 34.90342548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009d13d621128a5bc0153944dc9c7341402d78d157108a5bc027ecec759c73414099767b5a0f8a5bc0803a2f5fa873414025613a08158a5bc01498a9a4a97341400171b268158a5bc0db1bd71aa5734140e521f884118a5bc0caca8a3ca47341409d13d621128a5bc0153944dc9c734140
  bbox:
  - -110.1575567
  - 34.9032123
  - -110.1571871
  - 34.9036146
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000556 — Navajo County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Two-story local-brick courthouse, hipped roof, tower with belled pyramidal roof + arched openings, denticulated cornices, arched 2nd-floor windows, stone lintels/lugsills below, arched south entry with stone voussoirs, petrified-wood pedestals, rear brick additions. Photo looking NW viewed.

## Match decision

Chosen GERS `50a7fd19-c522-4b79-b0c7-16670bcefc4b` v3, score 90.0, dist 0.0 m,
area 745.9 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint area745.9 but bbox33.7x44.5m irregular = merged courthouse+additions/jail complex; main block modelled as subset within footprint, identity/footprint merged flagged.
Anchor = footprint ring vertex-mean (-110.15736683, 34.90342548), never the NRHP point
(-110.15732922299998, 34.90335582900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.7×44.5 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): all windows, entry and steps moved from the merged-complex bbox frame onto the modelled main-block walls (22x22 m subset) and tower walls; tower enlarged to 6x6 m with belled pyramid cap to 14.2 m. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 7.6 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 78000556 Navajo County Courthouse

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/1/3/4/2 = 2.60
Verdict: HELD
Largest discrepancy: all windows float detached around the building — openings were placed on the full merged-complex bbox segments, not on the modelled main-block walls
footprintProblem: merged

## Critique
Hip-roofed two-story brick main block subset with tower, belled pyramidal cap, cornices, arched entry, steps and petrified-wood pedestals is a reasonable massing attempt, and arched second-floor / lintelled first-floor window types are coded. In the render every window is detached in space around the subset block, which alone fails openings. Footprint is the merged courthouse/additions complex (745.9 m2); tower position/scale approximate.

## Regression / detail check
Window rhythm coded regular but spatially detached — regression-level defect; silhouette tower+hip present, tower underscaled; chimney present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: merged complex footprint modelled as 22x22 m main-block subset; tower cap reads as plain pyramid rather than belled pyramidal roof and tower position/scale approximate
footprintProblem: merged

### Critique
Two-story brick hip-roof block, tower, cornices, arched entry/windows and steps now coherent; all windows on modelled walls.

### Regression / detail check
Detached-window regression fully fixed vs stage-3; window rhythm regular, arched 2nd-floor type kept, signage none, chimney present.
