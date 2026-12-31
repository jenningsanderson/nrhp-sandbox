---
nrhp_ref: '92001540'
name: Kenyon's Department Store
state: rhode-island
county: Washington
city: South Kingstown
address: 344 Main St.
gers_id: 60bf0ddc-27a7-448f-8eef-b145e581091e
overture_version: 3
status: held
lon: -71.49941913
lat: 41.43800474
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001540
sculpt: sculpt.py
anchor:
  lon: -71.49941913
  lat: 41.43800474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000016a64aeff6df51c0fb68273916b84440937cdb02f8df51c00d22084614b84440da70581af8df51c0d2938d6214b84440bcb0355bf9df51c0ebf5381d12b84440abecbb22f8df51c05137ab9910b844406fa35c75f8df51c03f42830310b84440cf24fb31f7df51c0c3cab2710eb844405e521097f7df51c005a6d3ba0db8444082429836f7df51c0e1a1de420db8444028b517d1f6df51c0348694fa0db84440d5157d4ff6df51c0ff16ae580db8444047ff70fcf5df51c0110cd6ee0db8444035f6db8df4df51c0892e03290cb8444054b6fe4cf3df51c070cc576e0eb8444060eeee5cf3df51c064c279820eb84440d7df6d39f2df51c0157b1e9210b844408878358af6df51c0134fd1ec15b8444094b0259af6df51c0b91d75cf15b8444016a64aeff6df51c0fb68273916b84440
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 92001540 — Kenyon's Department Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- 1891/1899 2.5-story shingled wood-frame Queen Anne commercial block, narrow end to Main St (NW), SW flank on Kenyon Ave, gable-on-hip roof, prominent front gable through eaves, panelled peak on brackets over triple 2nd-story window, elliptical fanlights in front/rear gablets, jigsawn rafter ends, flaring shingle break between stories.
- Broad shallow SW ell (shed-roof SE part with end gable paired window, jerkin-head NW part with subsidiary entrance + triple window), irregular single/pair/ribbon windows 2/2 and 1/1, square fixed border-pane windows. 1924 1-story NE addition flat roof, 4 triple windows; 1924 3-bay storefront wraps sides, brick base, fluted pilasters, fascia/modillions/cornice, panelled parapet with raised centre name panel (plain band, no text), plate glass + frosted transoms, recessed centre entrance. Photo ph-01 Main St front viewed; interior ph-03 not modelled.

## Match decision

Chosen stored top candidate 60bf0ddc score33.4 dist6.6m area628.1m2, long NW-SE strip converging with narrow-end-to-Main long block+additions; 2c765b30 NE is adjacent commercial block, rejected. Footprint merged (main+addition+storefront), identity assumptive, held.
Chosen GERS 60bf0ddc-27a7-448f-8eef-b145e581091e (Overture version 3, footprint area
636.6m2, Overture height 8.210200309753418). Anchor = footprint ring
vertex-mean (-71.49941913, 41.43800474), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.6m /
   total 10.8m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

Main St 3-bay storefront with brick base, pilasters, fascia/parapet with plain name band, plate glass+transoms, recessed centre entrance and one-bay side wrap; front gable triple window, elliptical fanlights moved into front/rear gablets (rear gablet built), flaring shingle break, rafter brackets, pale shingle base colour.
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

parapet rebuilt as a vertical dark panelled band with panel dividers, side parapets, thin coping and raised centre name panel with plain pale name band over a dark flat storefront roof (no longer a pale shed roof, ph-01); front gable raised clear of the lowered long hip roof (ridge 10.8->10.2m; gable eave/ridge 9.8/12.0m) with taller triple window, vertical gable posts, panelled peak band and elliptical fanlight in the gablet. Merged footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

gable-on-hip roof rebuilt segmented with the hip starting behind the front gable block, so no hip plane crosses/obscures the front gablet fanlight (ph-1); side decks beside front gable at eave level; SW flank fenestration filled to documented irregular single/pair rhythm (Section 7) -- flank was sparse; shingle course lines on main block/SW ell plus course texture (TEXTURE shingle->clapboard, was flat), flaring story break kept; modillion/dentil row under storefront parapet coping; brick courses on storefront base. Rejected: shortening the long block -- length is the documented narrow-end Main St block + additions in the merged strip; dominance reduced via roof/flank legibility instead. Parapet, storefront and raised front gable confirmed at stage-7 kept. Merged footprint remains, so held.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 92001540 Kenyon's Department Store (independent critical judge, tranche W7)

Final scores: 2.5/1.5/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: The defining Main Street front — 1924 three-bay storefront, panelled parapet and prominent front gable with triple window — does not read at all; the render is a blank-roofed rear block with one window.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 2.5 — A long gable-on-hip block with side ell/addition blobs is present, but Section 7/photo ph-01 show a narrow end to Main St with front gable through the eaves and a 1-story storefront wrapping the sides; none of that hierarchy is legible and the roof dominates.
- **Openings:** 1.5 — Documented triple 2nd-story front window, elliptical fanlights in front/rear gablets, irregular 2/2 and 1/1 windows, ribbon/pair windows and plate-glass storefront bays. Render shows one square window and a round fanlight misplaced in the roof slope; storefront glazing is absent.
- **Features:** 2 — Elliptical fanlight and subsidiary volumes are hinted; panelled peak on brackets, jigsawn rafter ends, fluted pilasters, fascia/modillions/cornice, raised name panel and recessed centre entrance are missing.
- **Materials:** 2 — Shingled wood-frame Queen Anne block with brick storefront base renders uniform tan/grey; no shingle flare between stories, brick or plate glass.
- **Footprint:** 2 — README: assumptive match, merged footprint 636.6 m2 covering main+1924 addition+storefront; outline is an oversize strip that swallows the building's parts.

## Regression / detail pass
Fanlight in the roof plane is a silhouette-detail error (it belongs in the gablet). No over-complication — severe under-modelling of the commercial front, the building's identity.

## Concrete fixes
1. Model the Main St front explicitly: 3-bay storefront with brick base, fluted pilasters, fascia/cornice, panelled parapet with plain name band, plate glass with transoms and recessed centre entrance, wrapping one bay each side.
2. Restore the front gable through the eaves with panelled peak on brackets, triple 2nd-story window and elliptical fanlight in the gablet (front and rear).
3. Add the SW ell (shed + jerkin-head parts) and 1924 NE flat-roof addition with its triple windows as distinct lower volumes.
4. Apply shingle cladding with flaring story break and irregular-but-documented window rhythm on flank/rear; shrink main block within the merged footprint.

## Independent re-judge — stage-5
Re-judge scores: 3/3/3/2.5/2 = 2.7
Verdict: HELD
Largest discrepancy: The panelled parapet reads as a pale shed roof and the front gable/triple window/fanlight are submerged under an oversize long roof block.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3: narrow Main St end, long gable-on-hip block and side volumes are present vs Section 7/photo ph-01, but length/roof dominate and front-gable hierarchy is weak. Openings 3: 3-bay storefront with plate glass/transoms, recessed centre entrance, side wrap bay, triple window and fanlight in the gablet now read, though storefront glazing is shattered and flank windows are sparse slits. Features 3: brick base, pilasters, fascia/parapet with plain name band and rafter brackets landed; panelled peak/modillions remain token. Materials 2.5: pale shingle tone and flaring break, little brick/shingle texture. Footprint 2: assumptive merged 636.6 m2 strip covering main+addition+storefront. Regression vs stage-3: commercial front restored and fanlight relocated correctly, but parapet-as-roof is a new silhouette ambiguity.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/2.5/2 = 3.0
Verdict: HELD
Largest discrepancy: The assumptive merged 636.6 m2 strip and long oversize roof/flank still dominate the narrow Main St front.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf. Massing 3.5: narrow-end Main St block, storefront, side volumes and front gable raised clear of the lowered hip roof now give the documented hierarchy vs Section 7/photo ph-01, though length/roof still dominate and a roof plane partly obscures the gablet. Openings 3.5: 3-bay plate-glass storefront with transoms/recessed centre entrance, side wrap, triple 2nd-story window and fanlight in the gablet read; glazing shards are gone, flank windows remain sparse. Features 3.5: parapet is now a vertical dark panelled band with dividers, coping and raised plain name panel over a flat storefront roof, no longer a pale shed roof; pilasters/fascia present, modillions/panelled peak token. Materials 2.5: pale shingle/dark storefront palette, little shingle flare or brick texture. Footprint 2: merged main+addition+storefront strip, identity assumptive. Regression vs stage-5: parapet-as-roof and submerged front gable largely fixed, no new identity error.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/3/2 = 3.1
Verdict: HELD
Largest discrepancy: The assumptive merged 636.6 m2 strip and long oversize roof/flank still dominate the narrow Main St front.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (3ba80aa1). Own renders az270 (front+SW flank)/az0/az180 vs photo ph-01/Section 7. Massing 3.5: narrow-end Main St block, storefront, side volumes; gable-on-hip rebuilt segmented with hip starting behind the front gable, so stage-7 hip plane obscuring the gablet is gone and the fanlight is clear, but length/roof still dominate. Openings 3.5: 3-bay plate-glass storefront with transoms/recessed entrance, triple 2nd-story window, elliptical fanlight; SW flank fenestration filled to single/pair rhythm (now slightly too regular vs documented irregularity), no shards. Features 3.5: panelled parapet with dividers/coping/raised name panel preserved, modillion row, pilasters/fascia, flaring story break. Materials 3: shingle course lines + explicit pale shingle tone and brick courses on storefront base; tone still pale beige-leaning and courses dashed-regular, brick barely legible. Footprint 2: no-shorten rejection is evidence-based (documented long block + additions inset in merged strip), but identity assumptive and outline merged main+addition+storefront — footprint cap, not model. Regression vs stage-7: fanlight and sparse flank fixed, parapet/storefront intact, no new silhouette error.
