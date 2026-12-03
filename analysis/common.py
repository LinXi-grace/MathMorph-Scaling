from pathlib import Path
import hashlib,re
import numpy as np
import pandas as pd
U=Path(__file__).resolve().parents[1]/"data"
B=400
def seed(s):return int(hashlib.sha256(str(s).encode()).hexdigest()[:8],16)
def fold(s):return seed(s)%5
def family(m):
 s=m.lower()
 # Conservative deletion of entire developer lineages. Mixed systems remain distinct.
 for name,parts in {'Goedel':('goedel',),'DeepSeek':('deepseek',),'Kimina':('kimina',),'Pythagoras':('pythagoras',),'OpenAI':('openai/','gpt-','openai-o3'),'Anthropic':('anthropic/','claude','anthropic siege'),'Google':('gemini','google/'),'Qwen':('qwen',),'Moonshot':('kimi','moonshot'),'Meta':('meta/','muse-','llama4/'),'GLM':('glm/',),'xAI':('xai/',),'Mistral':('mistral',),'StepFun':('stepfun/',)}.items():
  if any(t in s for t in parts):return name
 return m.split('/')[0] if '/' in m else m
def config(m,l):return str(m).strip()+' | '+str(l).strip().lower()
def ident(s):
 if '|' in s:return config(*s.split('|',1))
 return s
def base(m):
 # Preserve model size / checkpoints (e.g. 1017). Collapse only explicit effort/search settings.
 s=m.split(' | ')[0].lower()
 s=re.sub(r' search=(true|false)$','',s)
 return re.sub(r'(?:[-_]+(?:high|low|medium|max|xhigh)(?:_128)?|--(?:high|low|medium))$','',s)
