---
nrhp_ref: '05000137'
name: Miami Community Church
state: arizona
county: gila
city: Miami
address: 305 Live Oak
gers_id: 0fffa3f6-570b-4440-98f3-e31072e1ce14
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest 15.1m, oversize footprint
lon: -110.86856705
lat: 33.39944085
eave_height_m: 7.6
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000137
sculpt: sculpt.py
anchor:
  lon: -110.86856705
  lat: 33.39944085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000060a4614296b75bc010406a1327b34040fea325459ab75bc02a0aaafc21b34040ad6c1ff296b75bc0ab2f01ae1ab340400e6d5bef92b75bc09065c1c41fb3404060a4614296b75bc010406a1327b34040
  bbox:
  - -110.8687909
  - 33.3992517
  - -110.8683432
  - 33.39963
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
    iteration continues; identity assumptive nearest 15.1m, oversize footprint
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000137 — Miami Community Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1920 Trost & Trost stucco-clad concrete church 'Spanish lines', rectangular plan, flat roof behind parapet with raked cornice, three-bay facade with pilasters, triangular central parapet, side bays suggesting bell towers (former Mission arch/bell), arched recesses with divided-light casements, paired entries. Photos viewed.

## Match decision

Chosen GERS `0fffa3f6-570b-4440-98f3-e31072e1ce14` v2, score 24.9, dist 15.1 m,
area 884.5 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Nearest candidate dist 15.1m, area 884.5m2 oversize/square vs rectangular church; modelled documented rectangular mass within footprint, flagged merged/oversize.
Anchor = footprint ring vertex-mean (-110.86856705, 33.39944085), never the NRHP point [-110.86818704899997, 33.399443735000034].
Identity flag: identity_held: assumptive nearest, oversize footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17×30 m block on footprint axes (u at 37.4°, front at +v), flat roof.
2. Openings/features: 2 floor(s), 3 front bays, 5 side bays, arch openings per Section 7/photos.
3. Refinement: stepped_parapet, cross, band, steps as documented; lettering not modelled.

Heights eave 7.6 m / total 9.0 m from nomination form and photo proportion.
Palette wall [0.82, 0.76, 0.66, 1], roof [0.5, 0.46, 0.42, 1], texture stucco. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Over-deep merged block reduced to nave with projecting side bell-tower bays; three-bay pilastered facade with paired entries and single tall arched openings (two-storey arch repetition removed); triangular central parapet and cross retained in documented composition. Regression: no dormer/chimney; side arches single-level.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 05000137 Miami Community Church

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Oversize merged footprint (884.5 m2) still yields an over-deep block; three-bay pilastered facade, paired entries and side bell-tower suggestions are weak, with arched openings repeated as two full storeys.
footprintProblem: merged

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 3/5, materials/color 4/5, footprint fit 2/5.
- Oversize merged footprint (884.5 m2) still yields an over-deep block; three-bay pilastered facade, paired entries and side bell-tower suggestions are weak, with arched openings repeated as two full storeys.

## Regression / detail check
Stepped/triangular parapet and cross are present; arches regular. No dormer/chimney invented, but cross/parapet sit as generic silhouette rather than documented facade composition. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Three-bay pilastered facade, paired entries, triangular parapet and side bell-tower bays are improved, but the model remains an over-deep block on an oversize merged footprint with a dominant plain roof slab.
footprintProblem: merged
Regression: two-storey arched repetition removed; single-level side arches, no dormer/chimney invented.
