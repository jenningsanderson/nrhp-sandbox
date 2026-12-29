import json,yaml,hashlib,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; HERE=Path(__file__).parent
phase=json.load(open(HERE/'phase1.json'))
# ref: county,status,eave,total,scores(massing,openings,features,materials,footprintFit),evidence,rejection,gaps,heldReason
INFO={
'86002921':('jackson','finished',12.6,14.2,(3.5,3.5,3,3.5,3.5),"3st+basement/attic Art Deco limestone 197x75ft flat stepped roof fluted pilasters NE facade eagles",["REASSIGNED 4ebff3d6 named Jackson County Offices 1327m2 23.5x59.5m contains 10 S Oakdale vs text 22.9x60.0m","Old 06dbf032 named courthouse 727m2 fragment rejected; 316f8c61 strip rejected"],["Eagles/pilaster detail abstracted unlettered","Colours from B&W photos + limestone text"],None),
'96000172':('jackson','finished',8.2,12.4,(4,4,3.5,3.5,4),"2st brick 50x100ft corbeled corner tower stringcourse apparatus doors arched upper windows",["REASSIGNED 8ad64b3f 457m2 15.1x30.4m =50x100ft exact, 121 E 6th sequence for 110 E Sixth","Old 6d56009e Portal Brewing 1030m2 rejected; Woolworth Building rejected named"],["Address renumbering assumptive","Tower cap simplified"],None),
'90000280':('jackson','finished',8.4,8.8,(4,4,3.5,3.5,3.5),"2st 50x85ft glazed brick pilasters large 2nd windows Carrara-glass storefront awnings",["SWAP 39085149 contains 221/225 E Main 423m2 15.6x28.5m vs 15.2x25.9m","Old 9d757716 contains 209/213 rejected; 23fe33d6 215 rejected oversize; 39085149 was Wilkinson held polygon"],["Depth +2.6m vs text","Signage not lettered"],None),
'82003727':('jackson','finished',8.6,9.0,(3.5,3.5,3.5,3.5,2.5),"2st Eastlake brick 20x140ft narrow facade bay window above storefront",["SWAP bed7d04e contains 217/219 E Main, 6.0m frontage=20ft exact","Old 39085149 contains 221/225 reassigned to Tayler-Phipps; 8496d4ff 231 rejected"],["Depth 28.1m truncated vs 42.7m text (rear to alley missing)","Bay simplified"],None),
'80003319':('jackson','finished',9.6,11.6,(3.5,4,3.5,3.5,3.5),"Bank 60x30ft buff brick granite base + Vaupel/Oregon Hotel 56x100ft plate-glass casements pilasters",["PAIR old 599c8ac6 named First National Bank + 4a1e24e5 named Vaupel Store/Oregon Hotel 510m2 16.7x30.5m","Single-polygon held reason resolved by modelling both contributing buildings; GERS=bank, Vaupel GERS in metadata"],["Bank polygon depth oversize vs 30ft","No signage lettering"],None),
'88001115':('jackson','finished',6.2,9.8,(3.5,3.5,3.5,3.5,3),"Mirror pair 2.5st tri-gabled ell Queen Anne wrap verandas shingle gables oriel",["PAIR f3635a16 contains 59 6th + 8e18be63 contains 77 6th, both exact addresses","Old eacb0fb7 55m2 fragment at 65 6th rejected; GERS=59, 77 GERS in metadata"],["77 polygon oversize 227m2 merges rear mass","Mirror detailing simplified"],None),
'91000043':('jackson','held',5.6,8.8,(3,3,2.5,3,2),"Planned ensemble 8 lots Colonial Revival/Bungalow/English Cottage/Mission weatherboard/shingle/stucco",["ENSEMBLE attempt old 24cb05d4 + 11/6/15/16 Corning polygons","8-lot/house identity vs 5 polygons; old polygon merges several houses, per-house identity unestablished"],["HELD footprint-fit 2/5: ensemble polygons do not delineate 8 houses"],"Ensemble footprint identity unestablished: 5 Overture polygons (old 24cb05d4 merges several houses) vs 8-lot Corning Court Ensemble; sculpted ensemble held, footprint-fit 2/5, needs per-house split/rematch in latest Overture 2026-12-16.0."),
'92000664':('jackson','finished',6.4,10.2,(4,4,3.5,3.5,4),"2st French Renaissance high hip clipped gables bullseye dormers brick/stucco 32x36ft+alcove",["REASSIGNED f9e80d1f 109m2 9.7x12.8m at 2336 Table Rock vs 9.8x11.0m+alcove","Nearest 0da2e3d1 contains 2386 rejected; 2402 candidates rejected"],["Alcove merged in polygon","Bullseye dormers simplified"],None),
'92001328':('jackson','finished',7.8,8.1,(3.5,4,3,3.5,2.5),"2st brick commercial 25x65ft flat cornice dual storefront paired arch-top windows",["LOBE old 0d765a37 named Peerless Hotel contains 243 4th, width 8.1 vs 7.6m","4350317d 233/237 and Peerless Restaurant 265 rejected named/address"],["Length 25.8 vs 19.8m rear addition merged, assumptive lobe"],None),
'98000626':('jackson','finished',4.6,8.6,(3.5,3.5,3.5,3.5,2.5),"Queen Anne cottage 1.5st 30x32ft front-gable jerkin wing veranda belvedere cutaway bay",["LOBE old ebb37530 contains exact 321 N Main 134m2 vs 89m2+veranda/bay","325/317 N Main candidates rejected by address sequence"],["Rear ell/shed merged in rectangle, assumptive"],None),
'82001506':('jackson','finished',4.4,7.8,(3.5,3.5,4,3.5,3),"Tudor Bungalow concrete block 1.5st 30x50ft incl veranda double-tier wrap veranda half-timber gables 3 chimneys",["LOBE old d22edcda contains exact 80 Hargadine 186m2 vs 139m2 incl veranda","e57f8964 contains 102 S Pioneer rejected despite NRHP point inside; 106 rejected"],["Oversize merges outbuilding/yard mass, assumptive"],None),
'80003318':('jackson','finished',6.0,10.4,(3.5,3.5,3.5,3.5,3),"Queen Anne/Eastlake 36x32ft west polygonal bay steep gables wraparound veranda stone foundation",["REASSIGNED 0a9db3f9 contains exact 364 Vista 182m2 articulated vs 107m2+bay/veranda","Old e28b832c 45m2 at 364-1/2 fragment rejected; 385 Pearl rejected"],["Polygon oversize merges veranda/rear mass"],None),
'96000629':('jackson','finished',4.6,8.2,(3.5,3.5,3.5,4,2.5),"1910 depot central 48x64ft8 + wings 34ft4, 48x126ft, red terra-cotta hip 7ft eaves stucco/brick",["LOBE old 3c575643 contains exact 147 N Front named Old Spaghetti Factory 903m2 vs 562m2 walls","142 N Front candidate rejected"],["Central length oversize merged, assumptive lobe; eaves in polygon"],None),
'91000168':('jackson','held',3.6,6.8,(3,3,3,3.5,2),"1st wood-frame ranger office shiplap gable centre porch timber posts 6/1 sash; residence/garage complex",["LOBE attempt old 0cec70ea named Star Ranger Station contains exact 6941 Upper Applegate 522m2 cross","Long a4ad1f95 polygon rejected; office lobe within cross not delineated"],["HELD footprint-fit 2/5: office vs residence/garage lobes unestablished"],"Footprint 0cec70ea 522m2 cross merges ranger office+residence/other station buildings; office lobe not delineated in latest Overture 2026-12-16.0, sculpted complex held footprint-fit 2/5 pending split/rematch."),
'92001331':('jackson','finished',4.8,11.5,(3.5,4,4,3.5,3),"90x26ft hipped stucco-concrete gable porches arched portal pilasters classroom bands belfry spire",["LOBE old d7349ea0 contains exact 8448 Wagner Creek 367m2 articulated porches+NE addition vs 217m2 main","Same-address fragment and 8394 candidates rejected"],["Porches/NE addition in polygon, main volume oversize"],None),
'81000492':('jackson','finished',4.8,14.2,(3.5,3.5,4,3.5,3),"T-plan 1.5st arm16x36+stem12x24 steep gables dormers hip porch white clapboard 18x18ft water tower",["LOBE old f93f123b named Frank E. Bybee House contains 4491 W Main 229m2 articulated T+tower","Unaddressed neighbour e46df03b rejected"],["Polygon oversize vs T+tower ~116m2, assumptive"],None),
'82003737':('marion','finished',5.6,6.9,(4,4,3.5,3.5,4),"1st brick 82x80ft 4 shop bays plate glass recessed entries canopy pilasters galvanized cornice skylights",["REASSIGNED 35870537 648m2 25.4x25.7m contains 363-367 State vs 25.0x24.4m","Old 37a3cab8 named Gray Building contains 393 rejected; 381 rejected"],["Shopfront detail simplified"],None),
'96001050':('marion','finished',4.2,7.4,(4,4,4,3.5,4),"1889 one-room front-gabled 24x32ft west vestibule rock-pier shiplap pent hood tall sash north bank",["REASSIGNED 8c75920a 89m2 8.4x10.6m contains 1156 Victor Point across road vs 7.3x9.8m","Old f9295f77 named Victor Point Elementary modern school rejected; fragment rejected"],["Address across road assumptive (1156 vs 1175)"],None),
'81000509':('marion','finished',6.0,9.4,(3.5,3.5,3.5,3.5,3.5),"Ensemble 841 John Minto L-plan gable porch, 835 Colonial Bungalow hip, 821 Douglas house",["ENSEMBLE old 4be71a67=821 + da5b30ee=835 + 868f89dc=841 exact Saginaw addresses","830 Saginaw opposite rejected; GERS=821, other GERS in metadata"],["Per-house detailing simplified"],None),
'79002122':('marion','finished',8.8,9.1,(3.5,3.5,3.5,3.5,2.5),"2st brick 1867 cast-iron arcade trabeated openings bracketed cornice remaining northerly 70ft",["SLICES old 4387dc35=233 Commercial + f1278f5b=223, combined 22.5m frontage vs remaining ~21.3m","247 Commercial claimed neighbour rejected; GERS=233, 223 GERS in metadata"],["Depth ~47m oversize rear mass in slices, assumptive"],None),
'80003353':('marion','finished',5.8,9.2,(3.5,3.5,3.5,3.5,2.5),"Federal 2st front wing 36ft + 1.5st back wing total 63ft shiplap gables embracing porch",["REASSIGNED/LOBE 4d2556f2 contains exact 12390 Sunnyview 414m2 farmstead mass, farmhouse lobe modelled","Old 4979e1d9 68m2 fragment rejected; neighbour rejected"],["Lobe delineation assumptive within farmstead polygon"],None),
'82003736':('marion','finished',13.2,21.7,(3,3.5,3.5,3.5,2.5),"4st brick main 37x120ft Mansard dormers west front central pavilion belfry spire U wings",["LOBE old 19541ce6 contains exact 840 S Main 2311m2 articulated main+U wings; main text-dimension prism on west lobe, wings lower","Fragment 3afd75ad rejected"],["Main/wings massing simplified; footprint-fit borderline 2.5"],None),
}
for county in ('jackson','marion'):
    idx_path=ROOT/f'models/oregon/{county}/index.yaml'
    idx=yaml.safe_load(open(idx_path))
    refs=[r for r,v in INFO.items() if v[0]==county]
    refs.sort(key=lambda r: 0 if r=='82003727' else 1)  # swap: Wilkinson vacates 39085149 for Tayler
    for ref in refs:
        _,status,eave,total,scores,ev,rej,gaps,held=INFO[ref]
        rec=phase['records'][ref]; t=rec['target']
        # find existing entry by ref
        old_key=next(k for k,e in idx['models'].items() if ref in (e.get('nrhpRefs') or []))
        entry=idx['models'].pop(old_key)
        # chosen gers from script builder mapping via phase candidates matching script? import CHOSEN
        import sys; sys.path.insert(0,str(HERE/'scripts'))
        from _builder import CHOSEN
        gers_list=CHOSEN[ref]; gers=gers_list[0]
        assert gers not in idx['models'],(ref,gers,'duplicate')
        model_path=f'models/oregon/{county}/models-by-gers/{gers}.gltf'
        data=(ROOT/model_path).read_bytes(); sha=hashlib.sha256(data).hexdigest()
        cand=next(c for c in rec['candidates'] if c['gers']==gers)
        is_held=status=='held'
        entry.update({'gersId':gers,'status':status,'publishable':not is_held,'held':is_held,
          'heldReason':held,'heldRefs':[ref] if is_held else [],'staleHeldReason':None,
          'modelFile':f'models-by-gers/{gers}.gltf','modelPath':model_path,'bytes':len(data),'sha256':sha})
        mats={'text':f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf',
              'photos':f'https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf',
              'asset':f'https://npgallery.nps.gov/AssetDetail/NRIS/{ref}'}
        entry['web']=[] if is_held else [{'ref':ref,'name':t['name'],'city':t['city'],'county':county.title(),
          'address':t['address'],'lon':cand['centroid'][0],'lat':cand['centroid'][1],'gers':gers,
          'confidence':'medium','provisional':True,'assumptive':True,'manual':True,'iterations':3,
          'eave':eave,'total':total,'bytes':len(data),'path':model_path,'gaps':gaps,'materials':mats,
          'matchEvidence':rej,'independentReview':False,
          'independentReviewNote':'same-agent critical judge second/third pass (depth 2/2); NOT independent review'}]
        meta=entry.get('metadata') or {}
        meta['gersId']=gers; meta['held']=is_held; meta['heldReason']=held
        model=dict(meta.get('model') or {})
        model.update({'slug':ref,'name':t['name'],'nrhpRef':ref,'nrhpRefs':entry['nrhpRefs'],'buildingId':gers,
          'eaveHeightM':eave,'totalHeightM':total,'bytes':len(data),'path':model_path,'held':is_held,
          'lon':cand['centroid'][0],'lat':cand['centroid'][1],'confidence':'medium','provisional':True,
          'applied':{'manual':True,'method':'manual-bespoke-sculpted-rematch',
            'script':f'conflation/oregon-jackson-marion/scripts/{ref}.py',
            'review':f'conflation/oregon-jackson-marion/reviews/{ref}-REVIEW.md'}})
        meta['model']=model
        score_d=dict(zip(('massingRoof','openingsBays','features','materials','footprintFit'),scores))
        prov=dict(meta.get('provenance') or {})
        prov.update({'overtureRelease':phase['release'],'gersId':gers,'evidence':[ev],'gaps':gaps,'iterations':3,
          'renders':[f'conflation/oregon-jackson-marion/renders/{ref}-render{i}.png' for i in (1,2,3)],
          'matchEvidence':rej,'footprintMismatch':held or 'rematch-lobe/merged assumptive, see matchEvidence',
          'independentReview':'same-agent critical judge (depth 2/2, NOT independent review)',
          'method':'MANUAL bespoke re-sculpt 2026-12-28 from nomination Text read + Photos viewed (cache conflation/oregon-jackson-marion/cache/), latest Overture 2026-12-16.0 via STAC per-target +1km envelope, candidate rejection/reassignment/lobe, render-vs-photo iteration x3 incl same-agent critical judge; no generic generator, no photo textures',
          'materials':[{'kind':'nominationText','url':mats['text'],'cache':f'conflation/oregon-jackson-marion/cache/{ref}-Text.pdf'},
                       {'kind':'nominationPhotos','url':mats['photos'],'cache':f'conflation/oregon-jackson-marion/cache/{ref}-Photos.pdf'},
                       {'kind':'nrhpAsset','url':mats['asset']}],
          'rematch':{'date':'2026-12-28','oldGers':old_key,'gersList':gers_list,'expansionM':1000,
                     'envelope1km':rec['envelope1km'],'phase1':'conflation/oregon-jackson-marion/phase1.json',
                     'scores':score_d,'assumptive':True}})
        meta['provenance']=prov
        meta['bestModel']={'kind':'manual','path':'model.gltf','script':f'conflation/oregon-jackson-marion/scripts/{ref}.py',
          'review':f'conflation/oregon-jackson-marion/reviews/{ref}-REVIEW.md','iterations':3,
          'renders':prov['renders'],'eaveHeightM':eave,'totalHeightM':total,'bytes':len(data),
          'held':is_held,'heldReason':held,'footprintMismatch':prov['footprintMismatch'],
          'materials':prov['materials'],'evidence':[ev],'gaps':gaps,'method':prov['method'],'scores':score_d,
          'reviewer':'same-agent critical judge second/third pass (depth 2/2, NOT independent review)'}
        entry['metadata']=meta
        idx['models'][gers]=entry
        # remove old model file if rekeyed and not reused by another entry/script target
        if old_key!=gers:
            reused=any(old_key in CHOSEN[r] for r in INFO)
            old_file=ROOT/f'models/oregon/{county}/models-by-gers/{old_key}.gltf'
            if not reused and old_file.exists():
                old_file.unlink(); print('removed old model',county,ref,old_key[:8])
        # review file
        mean=round(sum(scores)/len(scores),2)
        lines=[f"# {ref} {t['name']} — REVIEW (Oregon Jackson/Marion held rematch 2026-12-28)","",
          f"Match: {status} GERS {gers} (all modelled GERS {gers_list}) assumptive, old GERS {old_key}",
          "Rejection/reassignment/lobe evidence:"]+[f"- {x}" for x in rej]+["",
          f"Nomination: {mats['text']} | {mats['photos']} (cache conflation/oregon-jackson-marion/cache/{ref}-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)",
          f"Evidence: {ev}","",
          "## Iterations",
          "- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos",
          "- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)",
          "- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below","",
          "## Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)",
          f"Scores /5: massingRoof={scores[0]} openingsBays={scores[1]} features={scores[2]} materials={scores[3]} footprintFit={scores[4]} mean={mean}. Footprint-fit >=2.5 required to publish.",
          "","## Gaps"]+[f"- {x}" for x in gaps]+["",
          f"Result: {status} {model_path} bytes={len(data)} sha256={sha}"+(f" — {held}" if held else "")]
        (HERE/'reviews'/f'{ref}-REVIEW.md').write_text("\n".join(lines)+"\n")
        print(county,ref,status,gers[:8],len(data),'fit',scores[4])
    idx['overtureLatest']=phase['release']
    idx['oregonJacksonMarionRematch']={'date':'2026-12-28','refs':refs,'expansionM':1000,'crs':'WGS84; metric EPSG:32610',
      'phase1':'conflation/oregon-jackson-marion/phase1.json','overtureRelease':phase['release'],
      'note':'first feasible lobe/merged/address subset; no manifest regeneration, no push'}
    models=idx['models']
    idx['counts']={'entries':len(models),'finished':sum(e['status']=='finished' for e in models.values()),
      'held':sum(e['status']=='held' for e in models.values()),'queued':sum(e['status']=='queued' for e in models.values()),
      'publishableRefs':sum(len(e.get('web') or []) for e in models.values())}
    with open(idx_path,'w') as f: yaml.safe_dump(idx,f,sort_keys=False,allow_unicode=True,width=120)
    print(county,idx['counts'])
