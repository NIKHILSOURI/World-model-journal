"""Pull coding evidence from full-text files (one <corpus_id>.txt per paper, made with PyMuPDF).
Usage: python -I extract_evidence.py <text dir> <coding dir>
Writes evidence_auto.json (metric and baseline flags, memory and human-study snippets)
and evidence_cost.json (sentences that mention a cost). build_coding.py turns both into coding.csv.
High recall on purpose: every flag is checked by hand and corrected in coding_overrides.csv."""
import json,re,sys,os
TXT,OUT=sys.argv[1],sys.argv[2]
def body(t):
    c=re.search(r'(NeurIPS|ICLR|ICML)?\s*Paper Checklist',t)
    if c and c.start()>len(t)*0.5: t=t[:c.start()]
    m=[x for x in re.finditer(r'\n\s*(References|REFERENCES|Bibliography)\s*\n',t) if x.start()>len(t)*0.3]
    if m:
        s=m[0].start();a=re.search(r'\n\s*(Appendix|APPENDIX|Supplementary|SUPPLEMENTARY|A\s+(Implementation|Experimental|Additional|Hyperparameters|Details|Training)\b|[A-Z]\.\s*\d?\s*(Implementation|Experimental|Hyperparameters|Training) )',t[s:])
        t=t[:s]+(t[s+a.start():] if a else '')
    return re.sub(r'-\n(?=[a-z])','',t).replace('\n',' ')
def exp_part(t):
    m=re.search(r'(\d\.?\s+)?(Experiments?|Experimental (Setup|Results)|Evaluation|Results)\b',t[len(t)//5:])
    return t[len(t)//5+m.start():] if m else t
M={
 'agent_score':r'human[- ]normali[sz]ed|\bHNS\b|win rate|success rate|episode return|average return|mean return|cumulative reward|game score|achievement',
 'frame_quality':r'\bFID\b|\bFVD\b|LPIPS|PSNR|SSIM',
 'prediction_accuracy':r'prediction (error|accuracy)|next[- ]state accuracy|\bMSE\b|rollout error|reconstruction error|compounding error|exact match',
 'controllability':r'controllab\w+|action (accuracy|following|alignment)|ΔPSNR|delta[- ]PSNR|instruction following',
 'human_judgement':r'user study|\b\d+ (users|players)\b|preference (study|test)|participants|human (evaluation|raters|judges|ratings|study)|questionnaire|Likert',
}
B={
 'model_free':r'\b(PPO|DQN|Rainbow|IQN|SAC|A3C|A2C|TRPO|DDPG|TD3|QMIX|MAPPO|QPLEX|IQL|CQL|DrQ|CURL|SPR|BBF|IMPALA|R2D2|MADDPG|HAPPO|D4PG)\b',
 'world_model':r'\b(Dreamer\w*|PlaNet|SimPLe|IRIS|STORM|TWM|DIAMOND|MuZero|EfficientZero|MBPO|TD-MPC\d?|MAMBA|World Models|GameGAN|Genie|TreeQN|Hieros|DRAMA|TWISTER|Delta-IRIS|REM|MWM|PETS|STEVE|MAG)\b',
 'video_generator':r'\b(Wan\s?2\.\d|Diffusion Forcing|Vista|Cosmos|Stable Video|SVD|CogVideo\w*|Oasis|Context-as-Memory|VMem|CADDY|MoCoGAN)\b',
 'llm':r'\b(GPT-?\d\w*|GPT-4o|Llama\s?\d?|Qwen\w*|Claude|Gemini|T5|BERT)\b',
 'human_reference':r'human (reference|expert|player|gamer|baseline|performance|level)|superhuman|human experts',
}
H=r'(persistent|persistence|long[- ]term (memory|consistency)|revisit\w*|loop closure|memory maze|long[- ]horizon consistency|long[- ]range|drift)'
N=r'(\d+)\s+(participants|users|subjects|volunteers|human raters|raters|people)'
HW=r'\b(A100|V100|P100|H100|H200|A6000|A40|A4500|L40S?|RTX\s?\d{4}|GTX\s?\d{3,4}|Titan\s?\w*|TPU[- ]?v?\d*\w*|GPUs?|CPUs?)\b'
TIME=r'\b\d+(\.\d+)?\s*(GPU[- ]|TPU[- ])?(hours?|hrs?|days?|minutes|mins?|weeks?)\b'
RULES={
 'T':lambda s:re.search(TIME,s) and re.search(r'train|wall[- ]?clock|GPU|TPU|to (run|complete)|takes|took|required|requires|run time|runtime',s,re.I),
 'H':lambda s:re.search(HW,s) and re.search(r'\b(use|used|using|on|with|run|ran|trained|performed|conducted|equipped|single|one|\d+)\b',s,re.I) and not re.search(r'GPU memory|GPU[- ]hours',s),
 'P':lambda s:re.search(r'\d+(\.\d+)?\s*(M|B|K|million|billion|k)\s*(trainable\s+|learnable\s+)?(parameters|params)\b|(parameters|params|model size)\W[^.]{0,25}\b\d+(\.\d+)?\s*(M|B|million|billion)\b',s),
 'F':lambda s:re.search(r'\d+(\.\d+)?\s*(FPS|fps|frames per second|frames/s|steps per second|steps/s|it/s)\b|(latency|inference time|runtime|per[- ]step time|time per)\b[^.]{0,50}\d+(\.\d+)?\s*(ms|s|sec|seconds)\b|\d+(\.\d+)?\s*(ms|seconds)\s*(per|/)\s*(frame|step|turn|decision|action|move)',s),
 'M':lambda s:re.search(r'\d+\s*(GB|GiB)\b[^.]{0,30}(memory|VRAM|RAM)|(memory|VRAM)[^.]{0,30}\d+(\.\d+)?\s*(GB|GiB|MB)',s),
 'C':lambda s:re.search(r'\bFLOPs?\b|GPU[- ]hours|TPU[- ]hours|GPU[- ]days|TPU[- ]days|PF-?days|petaflop',s),
 'E':lambda s:re.search(r'\bkWh\b|CO2|carbon (footprint|emission)|energy consumption|\bJoules?\b|power (draw|consumption)',s,re.I),
 'X':lambda s:re.search(TIME+'|FPS|FLOPs|memory|parameters|latency|wall[- ]?clock|run ?time|inference (time|speed)|training (time|speed)',s,re.I) and re.search(r'\d+(\.\d+)?\s*[×x]\s*(faster|speed|fewer|less|more|slower|higher|lower|reduction|the)|speed-?up|faster than|slower than|compared (to|with)|versus|\bvs\.?|than (the )?(baseline|DreamerV|IRIS|STORM|DIAMOND|PPO|MuZero|EfficientZero)',s,re.I),
}
def snip(t,p,k=2):
    return [t[max(0,m.start()-90):m.end()+60].strip() for m in list(re.finditer(p,t,re.I))[:k]]
auto,cost={},{}
for f in sorted(os.listdir(TXT)):
    i=f[:-4];t=body(open(os.path.join(TXT,f),encoding='utf-8').read());e=exp_part(t)
    auto[i]={'metric':{k:bool(re.search(p,e,re.I)) for k,p in M.items()},
             'base':{k:sorted(set(m.group(0) for m in re.finditer(p,e,0 if k!='human_reference' else re.I)))[:8] for k,p in B.items()},
             'persist':snip(e,H,3),'human':snip(e,M['human_judgement'],2),'n_part':[m.group(0) for m in re.finditer(N,e)][:4]}
    sents=re.split(r'(?<=[.;])\s+(?=[A-Z(])',t)
    cost[i]={k:[s.strip()[:260] for s in sents if len(s)<900 and fn(s)] for k,fn in RULES.items()}
for name,d in (('evidence_auto.json',auto),('evidence_cost.json',cost)):
    json.dump(d,open(os.path.join(OUT,name),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(auto),'papers')
