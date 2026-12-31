---
nrhp_ref: '72000032'
name: White Horse Tavern
state: rhode-island
county: Newport
city: Newport
address: 26 Marlborough St.
gers_id: c78eab47-4f05-436b-8c8b-2ac838cf39c4
overture_version: 2
status: finished
lon: -71.3137887
lat: 41.4913818
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000032
sculpt: sculpt.py
anchor:
  lon: -71.3137887
  lat: 41.4913818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e9e9c83615d451c05bc1806fe4be44400dda50d614d451c021dd19b7e2be4440f62a8df312d451c03e6656a5e3be4440c09e65cc13d451c0f579d67fe7be4440139a249614d451c0c56b031ce7be44401f1730dc14d451c01e0df159e8be4440fa7c941117d451c084d89942e7be444042b9c89816d451c0de29d31ee5be44407845f0bf15d451c0b4345c89e5be44400188bb7a15d451c01ad2f24de4be4440e9e9c83615d451c05bc1806fe4be4440
  bbox:
  - -71.313908
  - 41.4912938
  - -71.3136567
  - 41.4914658
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: 01c58109-402c-4ab3-a186-e4e48cc5e03a
  rejudge_agent: d275482a-fa95-444a-ba6a-5ea784f80711
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000032 — White Horse Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Stage-5 fix after independent judge (stage-3 3/3/3/3.5/3 = 3.10 HELD, too-small); awaiting re-judge, no new score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Large five-bay two-and-one-half-story clapboarded building capped by gambrel roof, stone foundation, corner of Farewell and Marlborough, faces east; central Farewell entrance and Marlborough side entrance each six-panel door with transom, flat pilasters, entablature and pediment; 12/8 sash with moulded sills/caps; two-story shingled salt-box ell at rear north-west; large pilastered brick central chimney. Exterior red-painted clapboard (current tavern appearance).

## Match decision

Top fragment b8fdfa85 19.3/20.7m area30m2 rejected as fragment. Reassigned c78eab47 v2 (stored 14.6/25.4m, area213m2): published coordinates 41.491389,-71.31375 fall inside it, corner plan and substantial five-bay size match; fragment b8fd is separate north/ell piece not in chosen footprint, flagged too-small/provisional.
Chosen GERS c78eab47-4f05-436b-8c8b-2ac838cf39c4 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.31378871, 41.49138177), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 6.4m / total 9.8m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent re-judge after stage-5 fix.

## Stage-5 fix (judge stage-3: 3/3/3/3.5/3 = 3.10 HELD, too-small)

Rear ell rebuilt as legible two-storey shingled (roof-mat) salt-box/gable ell fenestrated on all exposed faces incl. north end; blank rear wall/roof shards eliminated, gambrel end profile walls added. Gambrel strengthened (steep lower slope to break v=+-3.6 at 8.6m, ridge 10.0m). Invented dormers removed; pilastered brick (roof-mat) chimney with thin trim cap. Clapboard texture.
Panelized walls/roofs, openings proud, valid texture in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-5.gltf`, sha256 `8dbbbca9039c5b58d71cae7a6c7280df8f3d81eb4195facc9a3084055d6ce643` (exact hash verified).
Facade-facing z-buffer renders (cache-newport-6/judge/72000032-stage5-sheet.png)
were rendered from that exact candidate hash and compared with
Section 7/photos. Held, publishable false, awaiting independent re-judge.

## Stage-7 fix (independent re-judge of stage-5: 3.5/3.5/3.5/3.5/3 = 3.40 FAIL)

Ell rebuilt as a true SHINGLED SALT-BOX, not a symmetric gable: weathered grey shingle walls (accent 0.32,0.35,0.38, distinct from brown roof and red clapboard) with proud shingle-course lines and corner boards, short steep front slope to an offset ridge at v=3.9/7.45 m and a long rear slope to v=7.5, salt-box end profiles with attic window, smaller ell sash. Central chimney now red brick (wall mat, cap 10.68 m) so ell/roof/chimney no longer merge in one brown. FOOTPRINT LABEL: the ell stands BEYOND the chosen footprint -- the separate north/ell fragment is excluded from c78eab47, footprint_problem too-small stands, identity provisional; GERS/footprint unchanged, no claim the ell is within the footprint.
Panelized walls/roofs, openings proud, valid texture/colours in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-7.gltf`, sha256 `ca37794126718fce70ef4ac1fe808dd512b592c3c3fe89f277c3db4e550e873b` (exact hash verified, 0 degenerate tris).
Facade-facing z-buffer renders (cache-newport-6/stage7-renders/72000032-sheet.png:
S/N/E/W facades, isometrics, top) were rendered from that exact candidate
hash and compared with Section 7/photos and the judge sheets. Held,
publishable false, awaiting independent re-judge; no new score claimed.

## Judge reviews

# Judge review — 72000032 White Horse Tavern

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/72000032-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: rear/ell massing collapses into a huge blank red wall with roof shards, and the gambrel profile is too weak — the signature roof does not read from the ends
footprintProblem: too-small

## Identity / match assessment

Provisional reassignment accepted with reservations: the 30 m2 top
fragment was rightly rejected; I verified published coordinates
41.491389,-71.31375 fall inside chosen c78eab47 (216 m2 by WKB) and the
corner five-bay mass fits Farewell/Marlborough. But the separate
north/ell fragment is outside the chosen footprint (too-small), so the
salt-box ell is modelled beyond/against the rooted plan and identity
remains provisional.

## Per-category justification

- Massing/roof 3/5: five-bay 2.5-storey block and central chimney are
  right, but the gambrel break is faint (upper slope too long/shallow vs
  the strong gambrel end profile in photos 3/5) and the rear ell reads
  as a blank slab with triangular roof shards in rear/isometric views.
- Openings/bays 3/5: east facade five bays with central door, south
  side door, regular sash — good. Rear elevation essentially blank;
  two tiny dormers on the front slope are invented (none in photos or
  Section 7).
- Features 3/5: both pedimented/entablature doorways present; large
  central chimney present but renders black with a white slab cap vs
  the photographed pilastered brick stack.
- Materials/color 3.5/5: red-painted clapboard is the documented current
  appearance; roof grey-brown plausible; chimney/trim colours off.
- Footprint fit 3/5: main block roots in the reassigned footprint;
  too-small flag stands because the ell fragment is excluded.

## Fix list (next round, largest first)

1. Rebuild rear ell as a legible two-storey shingled salt-box with
   openings; eliminate blank rear wall and roof shards.
2. Strengthen gambrel profile to the photographed end elevation.
3. Remove invented dormers; make chimney brick with a proper cap.

## Independent re-judge — stage-5 (stage-3 rematch Portsmouth)

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash (sha256 8dbbbca9039c...).
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Rear ell is legible and fenestrated but reads as a brown symmetric-gable block, not a shingled salt-box ell, and it sits outside the chosen footprint (separate north/ell fragment excluded, too-small); ell, roof and chimney share one brown family and merge.
footprintProblem: too-small

- Candidate verified byte-identical to rounds/stage-5.gltf, sha256 8dbbbca9039c... = README hash, different from stage-3; bbox 18.1x18.8 m, height 11.1 m (chimney above README total 10.0 m), 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge-renders/72000032-sheet.png (S/N/E/W + isos + top) vs README Section 7/photo evidence.
- Fixes verified: gambrel end profile now strong with profile walls and attic windows, invented dormers gone, central chimney brick-brown with trim cap, east five-bay facade with central pedimented door and Marlborough side door regular, rear ell two-storey and fenestrated on north/west/east faces (no blank rear wall or roof shards).
- Ell roof is symmetric gable rather than salt-box asymmetry and ell walls are roof-mat brown; window size uniform/oversized. Red clapboard/white trim palette correct. Too-small footprint caps footprint fit at 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash (sha256 ca3779412671...).
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 4.0, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: The shingled salt-box ell stands beyond the chosen footprint (separate north/ell fragment excluded, too-small, identity provisional), and its slate-blue-grey walls with sparse course lines are stronger than weathered shingle; the documented stone foundation is only a thin cream plinth.
footprintProblem: too-small

- Candidate verified byte-identical to rounds/stage-7.gltf, sha256 ca37794126718fce70ef4ac1fe808dd512b592c3c3fe89f277c3db4e550e873b = README hash; bbox 18.1x18.8 m, height 10.7 m, 2646 tris, 0 degenerate tris.
- Own facade-facing z-buffer sheet cache-newport-6/rejudge7-renders/72000032-sheet.png (S/N/E/W + isos + top, plus ell crop) vs README Section 7/photo evidence; no sculptor render relied on.
- Salt-box ell verified in north end profile and isometrics: offset ridge, short steep slope against the main block and long rear slope, grey shingle walls with proud course lines/corner boards and attic window, fenestrated on exposed faces — no longer a symmetric brown gable, and ell/roof/chimney no longer merge (red clapboard main block, brown gambrel roof, red-brick central chimney with trim cap).
- East five-bay facade with central pedimented door, Marlborough side door, strong gambrel end profiles and regular sash all read; no invented dormers. Too-small footprint caps footprint fit at 3.0 despite the pass.
