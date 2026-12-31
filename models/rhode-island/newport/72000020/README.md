---
nrhp_ref: '72000020'
name: Perry Mill
state: rhode-island
county: Newport
city: Newport
address: 337 Thames St.
gers_id: 7feb472b-9c03-4eb2-89a9-2c33fbab6924
overture_version: 1
status: finished
lon: -71.3149023
lat: 41.4840509
eave_height_m: 11.6
total_height_m: 12.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000020
sculpt: sculpt.py
anchor:
  lon: -71.3149023
  lat: 41.4840509
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bbd97ae129d451c04597dccdf8bd4440fd3ed29629d451c01ee85729f3bd4440df87838428d451c036583849f3bd44403386de8728d451c00c35af8ff3bd44407b5281ee26d451c09b1da9bef3bd44406915a2e826d451c036583849f3bd44408865338724d451c00c35af8ff3bd4440e7c990be24d451c03a1d6dc1f7bd4440da71c3ef26d451c0e1bdfe7ff7bd4440f8e6920527d451c0fe2c9622f9bd4440bbd97ae129d451c04597dccdf8bd4440
  bbox:
  - -71.3150562
  - 41.4839832
  - -71.3147295
  - 41.4841655
publishable: true
held_reason: null
footprint_problem: wrong-shape
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 950b0bd7-32e3-490a-a831-62f2e515bbac
  rejudge_agent: 5fcb081e-f351-4db3-9cac-6c821e17e44b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000020 — Perry Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `7e47a0c031bf0be74be70a1f1789108171f378f7a69d1299131af06da6bcf55b`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 1835 Alexander McGregor, 'monumental, rectangular, stone structure set with its east end to Thames Street... three stories tall with a flat roof, nineteen bays long and four bays wide across the streetfront'; native stone random ashlar warm sandy-brown, white granite quoins and sills/lintels of six-over-six sash; originally four stories with basilican monitor roof and Greek Revival tower, removed; 'tower has been replaced with a simple brick stair tower on the south side', brick tower/loading dock rear north, plate-glass storefront in Thames end. Photo 1: east stone front 4 bays, quoins, storefront, tall brick south tower, long south facade regular sash. Modelled at present 3-storey flat-roof state, 14 long bays fitted to 27m footprint (19 bays would not fit footprint length - flagged).

## Match decision

Chosen 7feb472b v1 score 90.0 point-in-footprint, area 425.1m2, 27.2x20.2m incl towers. Identity confident; bay count vs footprint length discrepancy flagged.
Chosen GERS 7feb472b-9c03-4eb2-89a9-2c33fbab6924 (Overture version 1).
Anchor = footprint ring vertex-mean (-71.31490228, 41.48405089), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Three storeys flat roof eave 11m (4th floor/basilican roof removed per text); brick stair tower 13.8m; Overture h8.1 rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

19 narrow bays (1.37 m spacing) fitted within the footprint length and depth narrowed for long-mill proportions/squat fix; invented arched tower windows removed (plain brick stair tower with slit sash), neutral dark flat roof (brick = roof slot), north dock articulated with loading door. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'ashlar', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

proportions less squat within the footprint: main depth narrowed 10.4 m to 8.8 m, eave raised 11.0 m to 11.6 m, stair tower/dock pulled in (total depth 15.2 m vs 27.6 m length). Thames (east) end fully fenestrated: documented 4 bays x upper two floors, plate-glass storefront bays + entrance door + plain sign band at ground; west end fenestrated 4 bays (was near-blank). Bay rhythm documented: nineteen documented bays kept at 1.37 m centres within the 26.5 m footprint length (footprint-compressed spacing, wrong-shape flag kept), sash narrowed to 0.78 m with thin trim only so stone piers separate them, not a white grid. Height 12.85 m (tower). Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'ashlar'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 809f60b6a5068e3487af279f06a742d62ea8769b1767ad9d6a9ac014a2f91799; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 9 (re-judge fix)

bay spacing/proportion improved within the footprint: nineteen documented bays spread over the full 27.5 m modelled length at 1.43 m centres (was 1.37 m), sash narrowed to 0.64 m, and proud stone piers (0.34 m wide, full height) added between every bay on both long facades so piers set the rhythm; main depth narrowed 8.8 m to 8.0 m and eave raised 11.6 m to 11.9 m, Thames/west ends refenestrated to the new depth. Bbox 28.6x14.4 m, height 12.85 m (tower). Wrong-shape footprint flag kept (19 bays still footprint-compressed). Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'ashlar'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-9.gltf`, sha256 c22cc61f81bc92d194945cdcd2678159bb4e6b1c2484ce6d761742d2a376fbe1; facade render (`render.png`) and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000020 Perry Mill

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(72000020-facade.png, 72000020-opp.png), not sculptor render.png.

Final scores: massing 2.5, openings 3.0, features 2.5, materials 3.0, footprint 2.5, mean 2.70
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Documented 19 bays long x 4 bays wide is not achieved — long facade shows ~7 sash columns and the block reads squat 27.9x20.0 m, so the monumental mill rhythm is lost.
footprintProblem: wrong-shape

## Identity / footprint
Identity confident (point-in score 90, 337 Thames St) but footprint 27.2x20.2 m cannot carry the documented 19-bay length; model fits far fewer long bays. Wrong-shape, not a reassignment issue.

## Assessment
- Massing: present 3-storey flat-roof state correct (4th floor/basilican monitor removed), south brick stair tower present but too wide/tall (13.85 m).
- Openings: east front storefront + sash above, regular 6/6-type grids; east bay count obscured by tower, long-side bay count far below 19 (README admits 14 fitted, render shows fewer columns).
- Features: white granite quoins/sills as corner strips good; tower arched windows invented vs plain brick stair tower in photo; north brick tower/loading dock a blank block in opposite view.
- Materials: warm sandy-brown stone + white granite correct in palette; flat roof coloured red-brown (roof material) reads as a solid slab roof, invented; explicit colours, 8 degenerate tris.
- Footprint: wrong-shape bay-count vs length, fp 2.5.

## Fix list
1. Decide honestly: either extend/re-bay to 19 narrow bays within footprint with spacing evidence, or record shortened present-day length with source; do not claim 14 if render shows ~7.
2. Make stair tower plain brick with slit/small openings per photo; neutral flat-roof colour; articulate north dock/tower.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint 3.0, mean 3.20
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 19 bays are fitted only by 1.37 m crowding in a 27.7x16.9 m block: length/depth proportion remains squat for a documented 19x4-bay mill, sash merge into a white grid, and the 4-bay Thames end is obscured/near-blank in opposite views.
footprintProblem: wrong-shape

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 a8cc3449ccf6...), different from stage-3; height 12.9 m, 0 degenerate tris.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/72000020-sheet.png vs README Section 7/photo evidence.
- Long facade now carries ~19 narrow bays over 3 storeys, flat roof now neutral dark, brick stair tower plain with slit sash (invented arches removed), north dock/loading door articulated, storefront and white granite quoins present.
- Bay-count fix is honest but proportion cost is real: windows too narrow/close vs photo regular sash; sandy stone/white granite palette good. Wrong-shape footprint, FP capped 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 19 documented bays still fit only at 1.37 m centres in the 27.6 m footprint length, so the long facade remains crowded/squat for a 19x4-bay mill even after narrowing depth to 8.8 m and raising the eave.
footprintProblem: wrong-shape

- Candidate verified byte-identical to rounds/stage-7.gltf and README sha256 809f60b6a506..., different from stage-5; bbox 27.6x15.2 m, height 12.9 m; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000020-stage7-sheet.png vs README Section 7/photo evidence.
- Thames (east, az90) check PASS: documented 4 bays x upper two floors, plate-glass storefront bays, entrance and sign band; west end now fenestrated; sash narrowed with stone piers separating bays (no longer a white grid), brick stair tower/dock pulled in, quoins present.
- Sandy random-ashlar tone/white granite palette good, flat dark roof correct for present state. Wrong-shape footprint caps footprint at 3.0; proportion cost keeps mean below bar.

## Independent re-judge — stage-9

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-9 verified in README and by hash.
Re-judge scores: massing 3.5, openings 4.0, features 3.5, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 19 bays remain footprint-compressed at 1.43 m centres in the wrong-shape footprint, so sash are narrower/taller than a true 19x4-bay mill; random ashlar is still smooth and the brick stair tower is saturated.
footprintProblem: wrong-shape

- Candidate verified byte-identical to rounds/stage-9.gltf and README sha256 c22cc61f81bc...; bbox 28.6x14.4 m, height 12.85 m; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000020-stage9-own-sheet.png vs README Section 7/photo evidence.
- Piers/proportion check PASS: proud full-height stone piers between every bay set the long-facade rhythm, depth narrowed/eave raised so it no longer reads squat, Thames 4-bay end with storefront and west end fenestrated, plain brick stair tower/dock present, flat roof and warm sandy stone with pale quoins/lintels match text/photo.
