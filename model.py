import os, json, time, urllib.request
class Model:
    def __init__(self, backend, model=None):
        self.backend=backend; self.model=model or os.getenv('ANTHROPIC_MODEL'); self.calls=0; self.input_tokens=0; self.output_tokens=0; self.seconds=0.0
        if backend=='anthropic' and (not self.model or not os.getenv('ANTHROPIC_API_KEY')):
            raise ValueError('Set ANTHROPIC_API_KEY and ANTHROPIC_MODEL before running.')
    def ask(self, system, prompt, mock):
        self.calls+=1; start=time.monotonic()
        if self.backend=='mock': result=mock
        else:
            req=urllib.request.Request('https://api.anthropic.com/v1/messages', data=json.dumps({'model':self.model,'max_tokens':256,'temperature':0,'system':system,'messages':[{'role':'user','content':prompt}]}).encode(),headers={'x-api-key':os.environ['ANTHROPIC_API_KEY'],'anthropic-version':'2023-06-01','content-type':'application/json'}, method='POST')
            with urllib.request.urlopen(req,timeout=60) as r: response=json.load(r)
            result=''.join(x['text'] for x in response['content'] if x['type']=='text'); usage=response.get('usage',{}); self.input_tokens+=usage.get('input_tokens',0); self.output_tokens+=usage.get('output_tokens',0)
        self.seconds+=time.monotonic()-start; return result.strip()
    def stats(self): return {'backend':self.backend,'model':self.model if self.backend!='mock' else 'scripted mock (not AI evidence)','calls':self.calls,'input_tokens':self.input_tokens if self.backend!='mock' else None,'output_tokens':self.output_tokens if self.backend!='mock' else None,'seconds':round(self.seconds,3)}

def cli(run):
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser(); p.add_argument('--backend',choices=['mock','anthropic'],default='mock'); p.add_argument('--model'); p.add_argument('--out',default='results/run.json'); p.add_argument('--n',type=int,default=20); args=p.parse_args()
    if args.n<1: p.error('--n must be positive')
    model=Model(args.backend,args.model); result=run(model,args.n); result['model_stats']=model.stats(); result['n']=args.n
    path=Path(args.out); path.parent.mkdir(parents=True,exist_ok=True); path.write_text(json.dumps(result,indent=2)+'\n'); print(json.dumps({k:v for k,v in result.items() if k!='trials'},indent=2))
