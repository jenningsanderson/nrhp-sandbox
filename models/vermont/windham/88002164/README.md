---
nrhp_ref: '88002164'
name: Bellows Falls Co-operative Creamery Complex
state: vermont
county: Windham
city: Rockingham
address: Island St.
gers_id: 9ca4c70c-2499-48a6-983c-970dfbda8790
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Fix verified: 72
  m slab decomposed into 3-story central block, curved southeast block with brick stepped-parapet end,
  shed wing/connector and heating plant with stack. Still held: connected complex now reads as disconnected
  blocks with gaps, curved block shows ~3 bays not 8, heating plant blank, reassigned merged footprint.'
lon: -72.44210630625
lat: 43.136036925
eave_height_m: 9.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002164
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Fix verified:
    72 m slab decomposed into 3-story central block, curved southeast block with brick stepped-parapet
    end, shed wing/connector and heating plant with stack. Still held: connected complex now reads as
    disconnected blocks with gaps, curved block shows ~3 bays not 8, heating plant blank, reassigned merged
    footprint.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
footprint_problem: reassigned merged complex footprint at published coordinates; NRHP point ~450m south;
  component blocks/heating plant merged in outline
sculpt: sculpt.py
anchor:
  lon: -72.44210630625
  lat: 43.136036925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000021000000a043cf1c481c52c004bc163e6c914540e7d88bb2481c52c05db928c46d9145409f9c572b491c52c02ca51ded6e9145407baccf8b491c52c0737ff5b86f914540ecc039234a1c52c073ef86d970914540320ba30f4c1c52c030229bf57391454003fa33724c1c52c036559c0f749145408b9823754c1c52c0fac6212c74914540bffb9930501c52c0b875374f75914540727b93f04e1c52c0e5266a696e91454018b49080511c52c0bc653d6b6d91454036fb4d72511c52c0998f5a176d9145401ee7919a511c52c08d576a076d91454018891a96501c52c0d1e80e62679145408fd08547511c52c0b94a1c1e6791454043e0ede64e1c52c0bcec325761914540fd8117224c1c52c045e4aa6862914540508072254c1c52c039dacc7c62914540f7651f1a4c1c52c02198fe8062914540bb1924334d1c52c0bf49d3a068914540d2133bbf4d1c52c08964236b68914540f645425b4e1c52c01c74aecd6b9145404b7e1f694b1c52c06fe29af16c914540aba399dd491c52c00245d1a8659145403a92cb7f481c52c08ab2124e66914540ffefe3c3471c52c0e509849d629145405e3d38e9471c52c00351418f629145401d684f13471c52c0172aff5a5e9145405456d3f5441c52c06437d8405f9145404230fd01451c52c0a9bd88b663914540129557f8441c52c0917bbaba63914540dc4aafcd461c52c010ac4fde6c914540a043cf1c481c52c004bc163e6c914540
  bbox:
  - -72.4424807
  - 43.135692
  - -72.441709
  - 43.1363925
publishable: false
---

# 88002164 — Bellows Falls Co-operative Creamery Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Bellows Falls Co-operative Creamery Complex MRA #8: connected blocks c.1918-1964, 3-story central concrete/block + multi-light metal windows, 1932 stucco-tile southeast block curved 8-bay east side, brick-veneered south facade stepped parapet, shed wings/loading docks, heating plant adjacent. MRA Section 7 used.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 9ca4c70c score 0.0, dist 0.0m, area 2195m2; evidence ['reassigned merged complex footprint at published coordinates; NRHP point ~450m south; component blocks/heating plant merged in outline']. Rejected neighbours: ef082fef (0, 234m), 111e88c0 (0, 270m), b0daaffa (0, 300m). Anchor = footprint ring vertex-mean (-72.44210630625, 43.136036925), never
the NRHP point ([-72.44228842599995, 43.13223287200003]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned merged complex footprint at published coordinates; NRHP point ~450m south; component blocks/heating plant merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 166°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   8 front bays, 6 side bays, window bands [(1.2, 3.6), (4.8, 7.4), (8.0, 9.4)].
3. Materials/refinement: ashlar texture, wall [0.76, 0.72, 0.66], roof [0.25, 0.25, 0.27];
   eave 9.0 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 1.5, HELD): Whole complex is one 72.1x64.9 m, 10.2 m tall slab (bounding box 2.10x the 2,229 m2 merged footprint) with tiny generic windows; the 3-story central block, curved 8-bay stucco-tile southeast block, stepped-parapet brick south facade, shed wings, loading docks and heating plant are all absent as distinct masses.

Fix applied: Merged-complex slab decomposed inside the outline: 3-story central block with multi-light window bands, curved 8-bay stucco-tile southeast block (arc-segment east side, brick south facade with stepped parapet), lower shed wing with loading doors/dock, connector, and separate heating-plant mass with stack; bounding-box walls (2.10x footprint) removed.
