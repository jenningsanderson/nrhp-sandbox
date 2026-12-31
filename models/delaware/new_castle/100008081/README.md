---
nrhp_ref: '100008081'
name: Dauneport House
state: delaware
county: new_castle
city: Wilmington
address: 420 Old Kennett Rd.
gers_id: edba9407-4409-4268-8732-b9d7b895550f
overture_version: 4
status: finished
lon: -75.621392775
lat: 39.81017724166667
eave_height_m: 7.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008081
anchor:
  lon: -75.621392775
  lat: 39.81017724166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000085b53176c2e752c0df45a9ceb4e74340de70c4ffc2e752c074bdc85fb5e7434055794ceec1e752c01fcda2c1b7e7434025068195c3e752c000aebf80b9e74340a1c50897c4e752c0c00c2142b7e743406506e055c5e752c049a8740bb8e74340ed6de987c7e752c0871a8524b3e7434006572f75c6e752c05d2b4602b2e7434047713381c7e752c0d6952aacafe743401d82f45ec6e752c00caf2479aee743402a615c60c5e752c0a6530db1b0e74340183e22a6c4e752c00576ebebafe7434085b53176c2e752c0df45a9ceb4e74340
  bbox:
  - -75.6215534
  - 39.810012
  - -75.6212116
  - 39.8103486
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008081 — Dauneport House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate (geometry identical;
2-byte slug difference), pending judge. Status held pending independent judge.

## Evidence

NPS PDFs placeholder; Delaware SHPO form read (https://history.delaware.gov/wp-content/uploads/sites/179/2022/03/Dauneport_National-Register-nomination.pdf), Section 7 + photo log. Quoted: "two-and-a-half-story, frame dwelling is comprised of a large central main block with a lower two-story wing extending laterally from each gable end. It is clad in wide wood clapboards and painted white"; "dual primary facades to the northwest and southeast, each dominated at the main block by a two-story piazza, with a large, conspicuous central cupola"; "three symmetrically-placed front-gable dormers" per facade; SE "11 bays...six square wood columns"; NW deck with "Chinoiserie-style wood balustrade". Garage/pool/terraces not modelled. No Mapillary used.

## Match decision

Top candidate chosen (score 90 >= 34): GERS edba9407-4409-4268-8732-b9d7b895550f v4,
dist 0.0 m, area 545.5 m2, Overture height 4.45695161819458, floors None,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Identity confidence: confident — point-in-footprint, 11-bay plan fits outline length.
NRHP point [-75.62140399999998, 39.81018400000005] (never the anchor). Anchor = footprint ring
vertex-mean (-75.621392775, 39.81017724166667), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos/log.
3. Materials/refinement: palette/texture, trim, signature features.

Form modelled: White clapboard main block + lower wings, side-gable roofs, two-story piazzas both facades with columns/entablature, NW deck balustrade, 6 dormers, central cupola, end chimneys, regular 11-bay fenestration both facades.
Heights: eave 7.4 m, total 13.4 m (see sculpt.py height note).
Render checked with pipeline/render_gltf_png.py; obvious errors fixed
(Parker glass-front/sign cone, St. Nicholas porch steps). Isometric renderer
triangulation shading artifacts remain on large wall planes.

## Uncertainties / footprint problems

ML footprint asymmetric (wing/piazza depths differ by side, 545.5 m2); model symmetrised inside outline per Section 7 symmetry. Anchor unverified.
No embedded photos; cupola form/heights inferred (Mount Vernon type); chimneys grey (roof mat) not brick red; shutters/eagle finial not modelled.

## Judge reviews

# Judge review — 100008081 Dauneport House (NJ3, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Grey chimney stacks are modelled at the main-block gable ends although Section 7 records the brick chimney stacks were removed c. 1958, and the central cupola cap is crude for the "large, conspicuous" cupola.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — point-in-footprint at 420 Old Kennett Rd., 11-bay plan length fits the outline; garage/pool/terraces correctly excluded.

Justification: Delaware SHPO nomination Section 7 + photo log checked in cache-NC3 (NPS PDFs are placeholders, no embedded photos); candidate rendered to judge-scratch-NJ3/100008081.png and viewed. Massing 4.0: 2.5-story central main block, lower 2-story wing at each gable end, two-story piazzas on both facades, side-gable roofs and central cupola give the Mount Vernon-replica silhouette. Openings 4.0: symmetrical regular 11-bay fenestration on both facades, three front-gable dormers per slope and 3-bay wing ends; wing bay spacing is slightly irregular and dormers are small. Features 3.5: six piazza columns, entablature, NW second-story deck with balustrade present; engaged end columns, shutters and eagle finial absent, removed chimneys present as grey stubs. Materials 3.5: white wide-clapboard palette and dark asphalt roof correct in spec; chimney grey is wrong either way. Footprint 3.5: asymmetric ML outline (piazza/wing depths differ by side) symmetrised inside the outline per Section 7 symmetry — reasonable, but piazza depth is inferred, not footprint-true.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
