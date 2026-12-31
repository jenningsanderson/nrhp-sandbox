---
nrhp_ref: 03000871
name: Central High School
state: north-dakota
county: Ramsey
city: Devils Lake
address: 325 Seventh St.
gers_id: f45865e4-89d4-4fff-baac-d2b9ea55518a
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Cream brick/panel
  row present but projecting central entry renders blank wedge; merged campus footprint cap remains.
lon: -98.86014921666667
lat: 48.115383091666665
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000871
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Cream brick/panel
    row present but projecting central entry renders blank wedge; merged campus footprint cap remains.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -98.86014921666667
  lat: 48.115383091666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000001900000047f47c1700b758c0d6cff643c70e484041d24c9c01b758c0be8d2848c70e484058141b9801b758c01c00bbe4c90e48404845ad7a0ab758c08d73e5fdc90e48401ec6ff780ab758c0693ba6eeca0e48405a12fb5f09b758c0aafc21ecca0e4840b415455909b758c0e921bf23cf0e4840986da7ad11b758c031163c3bcf0e4840b5cb6db111b758c0383b08f0cc0e4840a725b1ff15b758c0f0749dfccc0e484030c4a00216b758c0156b5d0fcb0e48406bbf10cd17b758c092e86514cb0e48408f39cfd817b758c04969368fc30e48404243ff0417b758c08a2ab28cc30e48404d7bef1417b758c0d7d2ed36b90e484095e535c016b758c042131736b90e4840e8e390c316b758c031242713b70e48407e7214200ab758c0c6b5ebefb60e484060144e1c0ab758c00c5c7924b90e4840fb4edda609b758c0e3dccb22b90e484090f7aa9509b758c0d1a86510c40e4840be4f55a101b758c0b43396fac30e48406a51fa9d01b758c02459d130c60e484071732a1900b758c03b9b9f2cc60e484047f47c1700b758c0d6cff643c70e48400b000000b5b1c86512b758c05503835ac20e48408b321b6412b758c03d31467fc30e4840c8afc4a810b758c05573147bc30e4840a435069d10b758c09ef24300cb0e484071033e3f0cb758c0e6b8aef3ca0e48409a82eb400cb758c00af1ed02ca0e4840b2344b5d0db758c0c82f7205ca0e4840054aaf720db758c04c11853bbc0e4840bbe12d4613b758c05849754bbc0e48408b46883c13b758c01442075dc20e4840b5b1c86512b758c05503835ac20e4840
  bbox:
  - -98.8608305
  - 48.1149578
  - -98.8593806
  - 48.1156992
publishable: false
---

# 03000871 — Central High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Central High School 1936 Art Deco/Moderne 2-story symmetrical, partial basement, light cream wire-cut brick with limestone, saw-tooth/header-bond panels between floors, projecting central entry on Seventh Street south with limestone steps, clean little-ornament design. Later additions excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `f45865e4-89d4-4fff-baac-d2b9ea55518a` v3, score 90.0, dist 0.0m,
area 4587.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in score 90 but outline is whole campus/additions; original 1936 block modeled in south portion, held.
Status: held pending judge. Held: point-in but merged campus footprint (4587m2 with additions); original block modeled, held.
Anchor = footprint ring vertex-mean (-98.86014921666667, 48.115383091666665), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.8m, total 9.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Projecting central entry, saw-tooth/header-bond panels and limestone detail weak; model sits in merged campus footprint. Stage-5 fix: cream brick via baseColorFactor, taller projecting central entry with arched opening and limestone cap, saw-tooth/header-bond panel row between floors, limestone band and broad steps. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
