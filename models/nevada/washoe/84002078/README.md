---
nrhp_ref: 84002078
name: El Cortez Hotel
state: nevada
county: washoe
city: Reno
address: 239 W. 2nd St.
gers_id: ff34e620-32f6-4a8a-95ee-562a9a5bc8c5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81699139166666
lat: 39.52652725
eave_height_m: 21.0
total_height_m: 22.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002078
anchor:
  lon: -119.81699139166666
  lat: 39.52652725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004b53a97e4af45dc0dada0c816dc343409f6ba9cd49f45dc02942453069c34340fcc3961e4df45dc054234fed67c3434050c829954bf45dc0dc6d72535ec3434092e865144bf45dc094d519845ec34340fea1f4e049f45dc0f99a8af95ec343405e51a5c148f45dc00b62a06b5fc34340943c8d6a47f45dc0abe39de85fc34340d0cda38746f45dc022b8db3f60c34340b23b93ec47f45dc0b8a008f368c34340bd70e7c248f45dc04b06802a6ec343403a1966b249f45dc0ec7310cf6dc343404b53a97e4af45dc0dada0c816dc34340
  bbox:
  - -119.817207
  - 39.5263161
  - -119.8168048
  - 39.5267995
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002078 — El Cortez Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1931 seven-story steel-frame brick Art Deco hotel, originally square plan west/south facades five bays (north additions nine bays west, two-story east addition), three horizontal sections: two-story storefront, guest floors recessed window strips/narrow brick pilasters metal 6-light casements, terra-cotta foliated ornament storefront+roofline, Art Moderne ground floor rounded corners (Section 7; photo looking north).

Cache: `cache-tranche2-5b/84002078-Text.pdf`, `84002078-Photos.pdf`, `84002078-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 105, point-in, name 'Hotel El Cortez', 1056 m2. Anchor = footprint ring vertex-mean (-119.8169914, 39.5265273),
never the NRHP point. Footprint 1056 m2, score 105.0, dist 0.0 m,
Overture name 'Hotel El Cortez', sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 5 side/rear bays, 7 floor(s),
   rect openings, features ['parapet', 'bands', 'sign_band'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 21.0 m, total 22.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height None checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 2.5/2.5/2.5/3/2 = 2.50 HELD. Largest discrepancy: 49x31m slab in 1056m2 fp, 5 stretched bays; sign band/brackets/quoins undocumented; storefront/guest division weak.
Fix: Shrunk 36x29m, 9 front bays with brick pilasters, 2-story storefront vs recessed guest strips, terra-cotta bands, rounded Moderne corner, 2-story east addition; generic sign/brackets/quoins removed.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
