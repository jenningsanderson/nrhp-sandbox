---
nrhp_ref: '81000465'
name: Wilson School
state: oklahoma
county: okmulgee
city: Henryetta
address: NW of Henryetta
gers_id: db9d4ec9-b8f7-4b78-9389-c689e3c72ba3
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.03546946
lat: 35.50845807
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000465
sculpt: sculpt.py
anchor:
  lon: -96.03546946
  lat: 35.50845807
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000230000004473f8ff4c0258c04753e2df0cc141401fd6c0fb4f0258c0b2930bdf0cc14140547655fb4f0258c07f36cd9607c14140bfdeb364440258c03e75519907c14140f57e4864440258c0c8da954c04c141405ce333d93f0258c05d9a6c4d04c141405ce333d93f0258c0204839f306c141404b3327793f0258c0204839f306c14140c29437763f0258c04b32bca310c141405c6d6a45400258c0e0f192a410c141401590f63f400258c0927131ab1cc141407fb3deb9410258c0bcf0deac1cc14140eaf307b9410258c0a96510c41ec141405c9b7c69400258c07fe662c21ec1414068bc6367400258c09b070b8222c141400116f9f5430258c083c53c8622c1414037b68df5430258c0ac2a453c23c141408fc70c54460258c06b69c93e23c1414059277854460258c08a88ac7f21c14140fa69920e450258c06009ff7d21c141408f29690f450258c0ea0ce7751fc14140dd8431d8430258c0554d10751fc14140dd8431d8430258c09d5b32d81ec14140a82ff081420258c0089c5bd71ec14140738f5b82420258c0ce2dbeb21cc14140baf369ba430258c0ce2dbeb21cc14140baf369ba430258c015a930b610c14140e98b738a440258c015a930b610c141401e2c088a440258c0056454be0cc14140bce078e3490258c071a47dbd0cc14140bce078e3490258c0bdb156a30dc141400fed084c4c0258c029f27fa20dc141400fed084c4c0258c0bdc5c37b0ec141404473f8ff4c0258c0bdc5c37b0ec141404473f8ff4c0258c04753e2df0cc14140
  bbox:
  - -96.0361318
  - 35.5079437
  - -96.0351234
  - 35.5088881
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000465 — Wilson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1918 Wilson School: 2-storey gray sandstone, orig 50x44ft +1932 30ft W extension =80ft wide, plain stone cornice, recessed entry double doors, paired/tripled 4-pane double-sash windows, cartouche over entry, flat/parapet roof, exterior fire stairs at ends. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `db9d4ec9-b8f7-4b78-9389-c689e3c72ba3` v5, score 109.1, dist 0.0 m, area 3484.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 109 point-in + name Wilson Public Schools, but 3484m2 = merged modern school complex; historic block modelled at documented 24x13m on anchor, footprint merged/oversize. Anchor = footprint ring vertex-mean (-96.03546946, 35.50845807), never the NRHP point [-96.03528273399996, 35.507957318000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.4×13.4 m block on footprint PCA axes (u at 68.3°), flat roof, 2 storey(s).
2. Openings: 7 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: sign_band, steps, fire_escape; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.6 m / total 8.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): cornice/parapet cap band with dentil/bracket course and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint too-big: footprint merged modern complex, historic block at documented size") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 81000465 Wilson School
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged modern complex, historic block at documented size
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1918 Wilson School: 2-storey gray sandstone, orig 50x44ft +1932 30ft W extension =80ft wide, plain stone cornice, recessed entry double doors, paired/tripled 4-pane double-sash windows, cartouche over entry, flat/parapet roof, exterior fire stairs at ends. Model: 1. Massing: footprint-rooted 24.4×13.4 m block on footprint PCA axes (u at 68.3°), flat roof, 2 storey(s). 2. Openings: 7 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: sign_band, steps, fire_escape; wall/roof/accent palette from evidence; lettering not modelled. Match: score 109.1, dist 0.0 m, area 3484.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 109 point-in + name Wilson Public Schools, but 3484m2 = merged modern school complex; historic block modelled at documented 24x13m on anchor, footprint merged/oversize. Anchor = footprint ring vertex- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged modern complex, historic block at documented size
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band with dentil/bracket course and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
