---
nrhp_ref: '84000569'
name: Young Women's Christian Association (Independent)
state: montana
county: Lewis and Clark
city: Helena
address: 501 N. Park St.
gers_id: 37076085-eeb6-4f11-8d90-5eb3a19aa74d
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/84000569/JUDGE.md
lon: -112.03974592941177
lat: 46.592187476470585
eave_height_m: 8.2
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000569.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000569.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000569
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/84000569/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03974592941177
  lat: 46.592187476470585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000011000000134f2ca688025cc04fbf55e8cd4b4740d28db0a888025cc06d1a80b2ce4b4740a17609988a025cc0b4e0eaa5ce4b47409555229a8a025cc049580a37cf4b4740f9252c3b8e025cc001648d1fcf4b4740054713398e025cc01ff30181ce4b474016f1e72590025cc0fc784375ce4b4740c8f77b1890025cc07bc03c64ca4b4740e1421ec18d025cc0f2385673ca4b4740406260c28d025cc0214729d7ca4b4740a1e936f28a025cc057fec6e8ca4b474042caf4f08a025cc0ec33677dca4b4740b42feaa488025cc063ac808cca4b4740d28db0a888025cc0d38f3cc6cb4b47409df0b7e287025cc0500d45cbcb4b47400e4dd9e987025cc0cc3c5eedcd4b4740134f2ca688025cc04fbf55e8cd4b4740
  bbox:
  - -112.0400481
  - 46.592114
  - -112.0395438
  - 46.5922612
  index_anchor_offset_m: 3.81
---

# 84000569 Young Women's Christian Association (Independent) — sculpting candidate (rebuild from scratch, tranche A)

501 N. Park St., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/84000569.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1338 triangles, 200906 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/84000569.pdf` / `.cache-nrhp-photos/84000569.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "two and one-half story Helena Y.W.C.A. building"
- "daylight basement reads as a full story at the east (rear) end"
- "wide, collonaded loggia/terrace is inset on the south facade"
- "entry portico on Park St. is rectilinear in design and features brick-faced wooden columns which support a second floor balcony"
- "A similar porch and balcony is attached to the east end"
- "simulated quoining fashioned in brick at the corners"
- "soldier course that wraps around the building between the basement and first floor levels"
- "brick belt course at the sill level of the second floor windows"
- "windows are predominately 4/1 double hung sash"
- "gently pitched hipped roof is finished with decorative modillions"
- "textured, earth tone bricks"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000569.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000569.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000569
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `37076085-eeb6-4f11-8d90-5eb3a19aa74d`, confidence medium, provisional True.
- Sculpt origin (anchor): lon -112.03974592941177, lat 46.592187476470585
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-23.12, 15.46],
  y[-8.12, 8.15]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Long brick block gentle hip, east porch mass, south loggia terrace, west portico, south+west shed dormers.
- Iteration 2 (openings/features/materials): 4/1 sash three rows south + inferred north, west entry, loggia French doors, dormer windows.
- Iteration 3 (sculptor refinement): Soldier + belt + modillion bands, corner quoining, YWCA sign band (no lettering), balcony slab, chimney, steps.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- North fenestration/dormer inferred regular; no north photo in PDF.
- Heights: eave 9.0m/ridge 12.1m from daylight-basement+2 floors and photo proportion; Overture height 8.2m, manifest total 11.4m.
- YWCA sign lettering not modeled (accent band only); sloping grade flattened to basement datum, west steps taller than in photo p.1.
- Footprint 16-gon followed for main walls incl. loggia inset/east porch; dormer/chimney positions from photos pp.1,3,5 approximate.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

South loggia recessed dark back wall with thicker columns, entablature, balusters and end piers; west portico entablature/pediment and square brick piers; south/west shed-dormer glazing grids with caps; east porch columns/balcony slab — massing separation against the slab read. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Rejudge note (one long slab under overscaled hip; loggia/portico/dormers
fragmentary) addressed: eave shelf and modillion row separating wall from
hip on all faces; bay pilasters (S/E/W) and alternating corner quoin blocks
breaking the slab into bays; soldier/belt courses all faces; south loggia
projected with arched colonnade spandrels, terrace, balustrade and enlarged
French doors; west portico projected with pediment outline, sign band and
double door; south dormers now a projecting pair plus west dormer, all with
glazing grids/caps/cheeks; east porch/balcony projected with balustrade;
south bay windows re-framed. `candidate.gltf` is now stage 6;
`iteration-6.png` rendered. Models-by-gers/index.yaml untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: hip roof shingle coursing + ridge
cap breaking the dark slab; south/west dormers re-faced in brick with real
windows and sloped shed caps (were boxy dark slabs); north pilasters and
proud north/east/west fenestration both upper floors so no long blank wall
on either azimuth; daylight basement stone band, larger basement windows
all faces, east grade steps. `candidate.gltf` = stage 7 (6,301 tris);
`iteration-7.png` two-panel standard+opposite. No self-judge; JUDGE.md,
index.yaml and models-by-gers untouched.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest discrepancy (one long brick slab under an overscaled near-flat hip; loggia/dormer zone cluttered; daylight-basement/grade read weak; windows X-irregular) addressed: hip roof lightened weathered with hip-ridge caps, slope courses, ridge cap and a deeper eave shelf separating wall from roof; slab broken by floor string courses and solid sash panels with trim crosses/lintels on south and north; south loggia simplified to a panelled balustrade with entablature and solid French-door panels; dormers cleaned to brick face, sash panels, trim cap/cheeks; stone daylight basement with east stone basement wall, basement windows, east retaining/grade terrace and steps, and a south loggia grade wall. `iteration-8.png` two-panel standard+opposite/principal. `candidate.gltf` = stage 8 (8,891 tris, 1,290,023 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# Judge — 84000569 Young Women's Christian Association (Independent)

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 2.5-story earth-tone brick, daylight basement east, inset colonnaded south loggia/terrace, west rectilinear portico with brick columns + balcony, east porch/balcony, simulated quoining, soldier/belt courses, 4/1 sash, gently pitched hip with modillions. Footprint 38.6x16.3 m; candidate 42.4x16.7x13.2 m (west portico beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000569.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000569.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 2.5 / 3.5 / 2.0 / 2.0 / 3.5 (mean 2.70)
  - Final (iteration-4-judge): 3.0 / 3.5 / 3.0 / 3.5 / 3.5 (mean 3.30)
- Largest discrepancy: Earth-tone brick rendered beige; massing read as one giant rectangular slab, loggia/portico/dormers barely readable, belt/soldier courses invisible.
- Fix applied: Stage 4: wall baseColorFactor (earth brick) + light pattern; south loggia colonnade + terrace balustrade, brick portico columns west, accent soldier/belt course bands south. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.30 < 3.5; return for loggia inset/portico/dormer massing separation**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 3.5 / 3.0 / 3.5 / 3.5 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Still reads as one long slab under overscaled hip; loggia inset/portico/dormers only fragmentary in iteration-5.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

- Judge: independent subagent, blind to prior JUDGE.md entries for this ID (not read); scored from iteration-6.png, an opposite-azimuth judge render of candidate.gltf, README evidence/gaps, and candidate bounds/materials. No sculpt.py, candidate, or index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.0, materials 3.5, footprintFit 3.5, mean 3.2
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: HELD
- Largest discrepancy: Still one long brick slab under an overscaled, near-flat hip; loggia/portico/quoins/pilasters present but dormers are boxy dark slabs on the roof, fenestration clusters at one end leaving long blank walls on both azimuths, daylight-basement/grade read weak.
- Impossible / missing evidence: No footprint impossibility (verified anchor, 16-gon followed; candidate 42.59x17.33 m vs footprint 38.58x16.27 m with projections); north fenestration/dormer inferred, sign lettering blank, grade flattened. Failure is mean/massing, not footprint.

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 3.5, mean 3.40
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Dormers/fenestration/quoins/portico improved on both azimuths, but still one long brick slab under overscaled near-flat hip; loggia/dormer zone cluttered, daylight-basement/grade read weak, windows X-irregular.
- Impossible / missing evidence: No footprint impossibility (verified anchor, 16-gon followed); north fenestration inferred, sign blank, grade flattened. Failure is mean/massing, just below bar.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `21a23651ed80e777af69ff953ac7d8726e6ce0c106a2babc292a9a8503e00111`
- Scores: massingRoof 3.0, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 3.5, mean 3.40
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Quoins, portico/balcony, regular sash, string courses and stone daylight basement improved on both azimuths, but it is still one long brick slab under an overscaled near-flat hip; south loggia/dormer zone remains cluttered and grade/basement read is weak.
- Impossible / missing evidence: No footprint impossibility (verified anchor, 16-gon followed); north fenestration inferred, sign blank, grade flattened. Failure is mean/massing, just below bar.
