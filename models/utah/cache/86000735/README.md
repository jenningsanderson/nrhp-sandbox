---
nrhp_ref: 86000735
name: Women's Residence Hall
state: utah
county: cache
city: Logan
address: Utah State University
gers_id: e0dcb19f-8ddb-4740-a804-75a45a582bec
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.80981901
lat: 41.740957
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000735
anchor:
  lon: -111.80981901
  lat: 41.740957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000260000003b56293dd3f35bc0f0805770e4de444011d77b3bd3f35bc0b5824b6ce3de44401b62bce6d5f35bc050471163e3de444092921e86d6f35bc092088d60e3de44409eca0e96d6f35bc032fa1bfee4de4440c1583a7ad7f35bc0af772403e5de44404af7297dd7f35bc0a95ec834e4de44404add8431d8f35bc0e51a553ce4de4440081c0934d8f35bc0f6b3588ae4de4440370affd8daf35bc04ab2b38de4de4440965753fedaf35bc088630223d4de4440550ca194daf35bc0c9247e20d4de44403dcad298daf35bc053b29c84d2de4440d289a999daf35bc0a626c11bd2de444073254c62daf35bc030ce84cbcfde4440ae4099ebd9f35bc0d8d07245cede4440f6effaccd9f35bc091aee309cede44405b8af557d9f35bc02c5f3c28cdde4440e5428aa6d8f35bc0e5565238ccde444027c286a7d7f35bc0c8fb276ecbde444063258ba0d6f35bc051f9d7f2cade444015fe0c6fd6f35bc0aafc21eccade4440f85dc76ed5f35bc0fdcc6acbcade4440a13e13abd0f35bc00ebc5aeeccde444001023164d0f35bc0262c3b0ecdde44409c9e1caacef35bc0f0880ad5cdde44403175fcbccef35bc061b47d7ecede44409ccc2ececef35bc05b67d718cfde444075ef9705c9f35bc0e85d06add1de444099c2de1fcaf35bc0bb3c4272d7de44401adaa5b2cdf35bc0aa059bdfd5de44400298d7b6cdf35bc04490decbd8de4440b63176c2cbf35bc0509abcb7d8de44400314d9bdcbf35bc044b3fc0ae3de44402cd505bcccf35bc0f1b4a107e3de4440f51494fdcef35bc0b6f81400e3de4440b4531800cff35bc0d3399a7ee4de44403b56293dd3f35bc0f0805770e4de4440
  bbox:
  - -111.8102413
  - 41.7405638
  - -111.8091444
  - 41.7413639
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fb3c75d4-3f64-46fc-bf36-ebb936eb0d70
  judge_agent: f9ff33e5-add9-4aad-80a3-07b9e399d349
  fix_agent: afd7c06f-2d3f-41de-b27f-eed4bd50b212
  rejudge_agent: d7d196fd-cdec-45cd-b031-15c634bc8be1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000735 — Women's Residence Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1936-37 Women's Residence Hall, USU, PWA Moderne yellow brick open-V plan, 2-story wings, large 3-story central entrance block at V intersection facing courtyard, flat roof, dark brown concrete coping + geometric railing, long narrow window panels as brown strips with metal spandrels, stepped parapet + round medallions on central block, corbelled corners, half-octagonal upper window heads. Photo p.1 viewed (wing + central block).

## Match decision

Point-in-footprint named 'Business Building (BUS)' 5258 m2 score 90; trace is V/courtyard polygon (outer+inner ring) possibly merged with later campus fabric, identity_held. Outer ring embedded; inner courtyard ring dropped from WKB (noted).
Anchor = footprint ring vertex-mean (-111.80981901, 41.740957),
never the NRHP point [-111.80938324599998, 41.74081227100004]. Footprint 5257.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name Business Building (BUS). Duplicate-GERS check: chosen GERS not in tranche-ut13
(absent) nor any prior UT tranche, and used by
this model only in UT-17 (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 11.2 m. Wings 2 stories, central block 3, from text/photo.
Gaps/inference are labelled above; unseen elevations follow the documented
bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 (fix round, UT-17)

Open-V angled wing prisms inset in merged trace (were parallel slabs), 3-storey centre at apex, brown window strips/spandrels both wing faces + ends, medallions, stepped parapet. Identity/merged trace still held; wing extents inferred from trace diagonal.

Regression check: openings kept as regular rectangles/arches/discs in documented bay rhythm on all elevations; no irregular overlapping openings added; beige trim bands thinned or moved to wall/accent material where not documented. `sculpt.py` clean, no arguments, FOOTPRINTS unchanged; `rounds/stage-5.gltf` = candidate; rendered and checked. Judge verdict remains HELD pending re-judge; identity-held items above remain held.

## Judge reviews

# JUDGE — 86000735 Women's Residence Hall (UT-17, independent judge, stage-4 gate)

Independent judge (did not sculpt this model). Rendered candidate.gltf at azimuths 0/90/180/270 with palette/texture-mean extraction (judge-ut17 sheets), compared with cached NPS Photos p.1 thumb (where digitized) and Section 7 evidence in README/cache-ut17. Flat-roof dark slabs in azimuth renders are projection artifact, not scored as geometry. Wall palette checked against sculpt.py WALL/TEXTURE and embedded texture mean.

Identity verification: Identity-held: name mismatch + merged/courtyard trace, inner ring dropped; stays HELD.

Final scores: 2/1/2/3/1 = 1.80
(massing/openings/features/materials/footprint-fit; pass = mean >= 3.5, no category < 3, footprint >= 3; identity-held stays HELD unless proven)
Verdict: HELD
Largest discrepancy: Open-V plan rendered as parallel slabs in 5257.6 m2 'Business Building (BUS)' trace (model bbox 86.1x74.7 m); wing window strips/medallions/coping essentially absent.
footprintProblem: merged
Fix instructions: Rematch V-plan footprint; angled wings, 3-story centre, brown window strips/spandrels, medallions.

Regression check: candidate.gltf is identical to rounds/stage-3.gltf; stage-1/2/3 present and monotonically more detailed by file size, no stage-3 regression in window regularity observed (windows remain regular rectangles/arches; no irregular overlapping openings introduced). Detail pass: silhouette features (towers/cupolas/dormers/chimneys/porches as applicable) checked against photo/Section 7 above; deficiencies are in Largest discrepancy/Fix instructions.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 45/225 and stage-3 at 45 for regression, compared with cache-ut17 Photos p.1 (placeholder where noted) + Section 7/README evidence and initial JUDGE verdict; painter-sort bowtie/X-window and roof-triangle artifacts discounted via other azimuth/glTF inspection, materials scored from glTF wall-texture mean + roof/trim/accent baseColorFactor (flat renderer ignores wall texture).
Re-judge scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Name-mismatch merged/courtyard trace (5,258 m2, 'Business Building') with wing extents inferred; open-V/3-storey centre/brown strips now present but strips sparse and scale huge (~60x60 m).
footprintProblem: merged
Regression check: Improvement not regression vs stage-3 parallel slabs: angled V wings, regular strip rhythm, flat roofs flat, medallions/stepped parapet added.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3 (identity-held stays HELD unless proven). Merged identity-held stays HELD, footprint <3, mean below bar.
