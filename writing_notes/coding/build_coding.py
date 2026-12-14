"""Build coding.csv: automatic evidence (autocode.json, costsent.json) + manual files.
Usage: python build_coding.py <coding dir> <writing_notes dir>"""
import csv,json,re,sys,collections as C
D,W=sys.argv[1],sys.argv[2]
auto=json.load(open(D+'/evidence_auto.json',encoding='utf-8'))
sent=json.load(open(D+'/evidence_cost.json',encoding='utf-8'))
use={r['corpus_id']:r for r in csv.DictReader(open(D+'/audience_use.csv',encoding='utf-8'))}
pm={r['corpus_id']:r for r in csv.DictReader(open(D+'/player_manual.csv',encoding='utf-8'))}
ov=C.defaultdict(dict)
for r in csv.DictReader(open(D+'/coding_overrides.csv',encoding='utf-8')): ov[r['corpus_id']][r['field']]=r['value']
inc=list(csv.DictReader(open(W+'/included_studies.csv',encoding='utf-8-sig')))
OWN=r'\b(we|We|our|Our|all experiments|each (run|seed|agent|experiment)|this (work|paper)|is trained|was trained|are trained|were trained|trained (on|for|with)|training (took|takes|requires|required))\b'
CK={'T':'cost_train_time','H':'cost_hardware','P':'cost_params','F':'cost_speed','M':'cost_memory','C':'cost_compute','E':'cost_energy','X':'cost_compared'}
AUD={'A':'agent','P':'player','AP':'both'}
TIM={'IMG':'training','REP':'training','AUG':'training','EXPL':'training','GEN':'training','CRED':'training','SRCH':'decision','PRED':'decision','DET':'decision','PLAY':'play','EVAL':'evaluation'}
MET={'agent_score':'agent score','frame_quality':'frame quality','prediction_accuracy':'prediction accuracy','controllability':'controllability','human_judgement':'human judgement'}
BAS={'model_free':'model-free RL','world_model':'world model','video_generator':'video generator','llm':'language model','human_reference':'human reference'}
rows=[]
for s in inc:
    i=s['corpus_id'];u=use[i];a=auto.get(i);c=sent.get(i);o=ov[i];p=pm.get(i,{})
    r={'cite_key':s['cite_key'],'corpus_id':i,'year':s['year'],'audience':AUD[u['audience']],'model_use':u['model_use'],
       'timing':';'.join(dict.fromkeys(TIM[x] for x in u['model_use'].split(';'))),'full_text':u['full_text']}
    for k,f in CK.items():
        v='' if c is None else ('Y' if any(re.search(OWN,x) for x in c[k]) else 'N')
        r[f]=o.get(f,v)
    r['costs_reported']='' if c is None else sum(r[f]=='Y' for f in list(CK.values())[:7])
    mets=[MET[k] for k,v in a['metric'].items() if v] if a else []
    bas=[BAS[k] for k,v in a['base'].items() if v] if a else []
    uses=u['model_use'].split(';')
    if True:
        if 'PLAY' in uses or 'EVAL' in uses: prim=next((m for m in ('frame quality','controllability','human judgement','prediction accuracy') if m in mets),'')
        elif set(uses)<= {'PRED','DET'}: prim='prediction accuracy'
        else: prim='agent score'  # the agent's task performance is what these uses are judged by
    r['benefit_metrics']=o.get('benefit_metrics',';'.join(mets));r['primary_benefit']=o.get('primary_benefit',prim)
    r['baseline_types']=o.get('baseline_types',';'.join(bas))
    for f in ('persistence_test','longest_horizon','human_study','human_n','human_role'):
        r[f]=o.get(f,p.get(f,'N' if f in ('persistence_test','human_study') and c is not None else ''))
    r['check']=('manual and automatic' if (o or p) else 'automatic') if c is not None else 'no full text'
    rows.append(r)
with open(D+'/coding.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
assert len(rows)==155 and len({r['corpus_id'] for r in rows})==155
coded=[r for r in rows if r['check']!='no full text']
print('rows',len(rows),'coded',len(coded))
for f in list(CK.values()): print(f,sum(r[f]=='Y' for r in coded))
print('audience',C.Counter(r['audience'] for r in rows));print('primary',C.Counter(r['primary_benefit'] for r in coded))
