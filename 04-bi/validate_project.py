from pathlib import Path
import base64,csv,datetime as dt,hashlib,itertools,json,math,re,statistics
from collections import defaultdict,Counter
import jsonschema
ROOT=Path(__file__).resolve().parent
P=ROOT/'PROTANNI_BI'; MODEL=P/'PROTANNI.SemanticModel'; REPORT=P/'PROTANNI.Report'; D=REPORT/'definition'; SRC=ROOT/'source-csv'
load=lambda p: json.loads(p.read_text(encoding='utf-8'))
# Full JSON schema validation for locally retrieved Microsoft metadata and page schemas.
schemas={}
for f in (ROOT/'schemas').glob('*.json'):
    s=load(f);schemas[s['$id']]=s
validated=[]
for f in P.rglob('*'):
    if f.suffix not in ('.json','.bim','.pbism','.pbir','.pbip'):continue
    x=load(f)
    if x.get('$schema') in schemas:
        jsonschema.Draft7Validator(schemas[x['$schema']]).validate(x);validated.append(f.relative_to(P).as_posix())
print('Microsoft JSON schema validated files:',len(validated))
assert len(validated)==10,validated  # 5 metadata files + 5 page files
meta=load(P/'PROTANNI.pbip'); link=load(REPORT/'definition.pbir')
assert (P/meta['artifacts'][0]['report']['path']).resolve()==REPORT.resolve()
assert (REPORT/link['datasetReference']['byPath']['path']).resolve()==MODEL.resolve()
manifest=load(SRC/'manifest.json');data={}
for n,m in manifest['tables'].items():
    p=SRC/(n+'.csv');assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256']
    with p.open(encoding='utf-8',newline='') as f: r=list(csv.DictReader(f));assert len(r)==m['rows'] and list(r[0].keys())==m['columns'];data[n]=r
    assert len({tuple(row[k] for k in m['primary_key']) for row in r})==len(r)
mod=load(MODEL/'model.bim')['model']; tables={t['name']:t for t in mod['tables']}; assert len(tables)==len(mod['tables'])
assert all(n.strip().casefold()!='measures' for n in tables), 'Reserved Power BI table name'
cols={n:{c['name']:c for c in t['columns']} for n,t in tables.items()}; measures={m['name']:m for m in tables['Business Metrics']['measures']}
for e in mod['expressions']:
    name=e['name'].removeprefix('stg_'); s='\n'.join(e['expression']); segments=re.search(r'EmbeddedCsv = Text.Combine\(\{(.*?)\}\)',s,re.S).group(1)
    b64=''.join(re.findall(r'"([A-Za-z0-9+/=]+)"',segments)); assert base64.b64decode(b64)==(SRC/(name+'.csv')).read_bytes()
    assert 'Table.TransformColumns' in s and 'Csv.Document' in s
assert len(mod['expressions'])==12
for r in mod['relationships']:
    a,b=cols[r['fromTable']][r['fromColumn']],cols[r['toTable']][r['toColumn']]
    assert a['dataType']==b['dataType'],r
    assert r['crossFilteringBehavior']=='oneDirection' and r['toCardinality']=='one'
    assert b['isKey'],r
# Check active filter paths have no directed ambiguity. Direction from dimension to fact.
edges=defaultdict(list)
for r in mod['relationships']:
    if r.get('isActive',True):edges[r['toTable']].append(r['fromTable'])
for n in tables:
    count=Counter()
    def walk(v,stack):
        assert v not in stack,('cycle',v)
        for k in edges[v]:count[k]+=1;walk(k,stack+[v])
    walk(n,[]); assert max(count.values(),default=0)<=1,(n,count)
for t in tables.values():
    assert len(t['partitions'])==1 and t['partitions'][0]['mode']=='import'
    for c in t['columns']:
        if 'sortByColumn' in c:assert c['sortByColumn'] in cols[t['name']]
for m in measures.values():
    dx='\n'.join(m['expression']) if isinstance(m['expression'],list) else m['expression']
    for table,col in re.findall(r"'([^']+)'\[([^\]]+)\]",dx):assert col in cols[table],(m['name'],table,col)
    # Strip fully qualified column refs; remaining bracket refs must resolve to measures.
    dx=re.sub(r"'[^']+'\[[^\]]+\]",'',dx)
    for ref in re.findall(r'\[([^\]]+)\]',dx): assert ref in measures,(m['name'],ref)
    # Parenthesis balance outside DAX double quoted strings.
    clear=re.sub(r'"(?:[^"]|"")*"','',dx)
    depth=0
    for ch in clear:
        if ch=='(':depth+=1
        elif ch==')':depth-=1;assert depth>=0,m['name']
    assert depth==0,m['name']

pages=load(D/'pages'/'pages.json');allvisuals=0; visual_ids=set();page_summary=[]
for pid in pages['pageOrder']:
    path=D/'pages'/pid; page=load(path/'page.json'); assert pid==page['name']
    vs=[load(f) for f in (path/'visuals').glob('*/visual.json')]; ids={v['name'] for v in vs};assert len(ids)==len(vs) and not ids&visual_ids;visual_ids|=ids
    def chkfield(f):
        kind,obj=next(iter(f.items()));t=obj['Expression']['SourceRef']['Entity'];prop=obj['Property']
        if kind=='Measure':assert t=='Business Metrics' and prop in measures,(kind,t,prop)
        elif kind=='Column':assert prop in cols[t],(kind,t,prop)
        else:raise AssertionError(kind)
    for v in vs:
        p=v['position'];assert 0<=p['x'] and 0<=p['y'] and p['x']+p['width']<=page['width'] and p['y']+p['height']<=page['height'],v['name']
        assert (path/'visuals'/v['name']/'visual.json').exists()
        for r,state in v['visual'].get('query',{}).get('queryState',{}).items():
            for pr in state['projections']:chkfield(pr['field'])
        for sort in v['visual'].get('query',{}).get('sortDefinition',{}).get('sort',[]):chkfield(sort['field'])
    for a,b in itertools.combinations(vs,2):
        A=a['position'];B=b['position']; assert not (A['x']<B['x']+B['width'] and A['x']+A['width']>B['x'] and A['y']<B['y']+B['height'] and A['y']+A['height']>B['y']),('overlap',pid,a['name'],b['name'])
    for inter in page['visualInteractions']:assert inter['source'] in ids and inter['target'] in ids and inter['source']!=inter['target']
    assert sum(v['visual']['visualType']=='slicer' for v in vs)==2
    page_summary.append([page['displayName'],len(vs)]);allvisuals+=len(vs)
report=load(D/'report.json')
for package in report['resourcePackages']:
    for item in package['items']:assert (REPORT/'StaticResources'/package['name']/item['path']).exists(),item
print('Structure / data integrity / relationships / field bindings / visual bounds passed:',len(tables),'tables',len(measures),'measures',allvisuals,'visuals')
# Independent benchmark of the Phase 1 SQL semantics, not an execution of M/DAX.
T=lambda s:s=='true'
DTE=lambda s:dt.date.fromisoformat(s[:10])
UTC=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'))
week=lambda d:d-dt.timedelta(days=d.weekday())
profiles={r['user_id']:r for r in data['profiles']};events=defaultdict(list);subs=defaultdict(list);routines=defaultdict(list)
for row in data['product_events']:events[row['user_id']].append(row)
for row in data['billing_subscriptions']:subs[row['user_id']].append(row)
for row in data['routines']:routines[row['user_id']].append(row)
core=lambda r:r['surface']=='Today' and r['event_name'] in ('task_completed','routine_completed')
active=lambda r:r['event_name']!='onboarding_completed'
activated=[];ttfv=[];d7=[];d30=[];eligible7=[];eligible30=[];trial=[];paid=[];churn=[];routine=[];ai=[]
end=dt.date(2026,6,30)
for u in data['users']:
    i=u['user_id'];p=profiles[i];s=DTE(u['created_at']);ev=events[i];c=[UTC(r['occurred_at']) for r in ev if core(r)]
    if T(p['onboarding_completed']) and c:
        activated.append(i); ttfv.append((min(c)-UTC(u['created_at'])).total_seconds()/3600)
        if routines[i]:routine.append(i)
        if any(r['surface']=='AI' for r in ev):ai.append(i)
    if subs[i]:trial.append(i)
    if any(r['starts_at'] for r in subs[i]):paid.append(i)
    if any(r['starts_at'] and r['canceled_at'] for r in subs[i]):churn.append(i)
    for days,elig,ret in [(7,eligible7,d7),(30,eligible30,d30)]:
        if s+dt.timedelta(days=days+6)<=end:
            elig.append(i)
            if any(active(r) and s+dt.timedelta(days=days)<=DTE(r['event_date'])<=s+dt.timedelta(days=days+6) for r in ev):ret.append(i)
weekly=defaultdict(set);weekly_active=defaultdict(set);user_week_days=defaultdict(set)
for r in data['product_events']:
    date=DTE(r['event_date']);w=week(date);u=r['user_id']
    if active(r):weekly_active[w].add(u)
    if core(r):weekly[w].add(u);user_week_days[(w,u)].add(date)
rev=defaultdict(list)
for r in data['subscription_revenue']:
    if T(r['is_active_paid']):rev[r['month_start_date']].append(r)
last=rev['2026-06-01'];mrr=sum(float(r['normalized_mrr']) for r in last);paidsnap=len({r['user_id'] for r in last});newmrr=sum(float(r['normalized_mrr']) for r in last if T(r['is_new_mrr']))
result={'Qualified Visits':sum(T(r['is_qualified_visit']) for r in data['acquisition_touches']),'Attributed Signups':sum(T(r['converted_to_signup']) for r in data['acquisition_touches']),'Signups':len(data['users']),'Onboarded Users':sum(T(p['onboarding_completed']) for p in profiles.values()),'Activated Users':len(activated),'Median Time to Value (h)':statistics.median(ttfv),'Trial Users':len(trial),'Paid Users':len(paid),'Observed Churned Users':len(churn),'D7 Eligible Users':len(eligible7),'D7 Retained Users':len(d7),'D30 Eligible Users':len(eligible30),'D30 Retained Users':len(d30),'WCVU - Last Full Week':len(weekly[dt.date(2026,6,22)]),'Highest weekly WCVU':max(len(v) for v in weekly.values()),'Routine Adopters (activated)':len(routine),'AI Adopters (activated)':len(ai),'Avg Core Days per WCVU':sum(len(v) for v in user_week_days.values())/len(user_week_days),'MRR USD':mrr,'New MRR USD':newmrr,'Active Paid Subscribers':paidsnap,'ARPU USD':mrr/paidsnap}
result.update({'Visitor to Signup %':result['Attributed Signups']/result['Qualified Visits'],'Onboarding Completion %':result['Onboarded Users']/result['Signups'],'Activation Rate %':len(activated)/len(data['users']),'Trial Start Rate %':len(trial)/len(activated),'Trial to Paid %':len(paid)/len(trial),'Observed Churn %':len(churn)/len(paid),'D7 Retention %':len(d7)/len(eligible7),'D30 Retention %':len(d30)/len(eligible30),'Routine Adoption %':len(routine)/len(activated),'AI Adoption %':len(ai)/len(activated)})
expected={'Qualified Visits':300,'Attributed Signups':80,'Signups':80,'Onboarded Users':66,'Activated Users':51,'Median Time to Value (h)':35,'Trial Users':25,'Paid Users':12,'Observed Churned Users':1,'MRR USD':90,'Active Paid Subscribers':11,'Highest weekly WCVU':25,'Routine Adopters (activated)':33,'AI Adopters (activated)':21}
for k,v in expected.items():assert math.isclose(result[k],v,abs_tol=1e-8),(k,result[k],v)
assert len(data)==12 and sum(len(r) for r in data.values())==4825
print('Phase 1 benchmark checks passed:',len(expected))
for k,v in result.items():print(k,round(v,5))
# Retention by activation: cross-check Q15.
act=set(activated);ret=set(d30); assert math.isclose(len(act&ret)/len(act),42/51);assert math.isclose(len(ret-act)/(80-len(act)),2/29)
print('Q15 activated vs non-activated D30 verified.')
print('Pages:',page_summary)
qa={'status':'static checks passed; Power BI Desktop open, M refresh, DAX engine, and visual rendering still require validation','source_git_blob':manifest['source_git_blob'],'source_tables':len(data),'source_records':4825,'model_tables':len(tables),'staging_queries':len(mod['expressions']),'relationships':len(mod['relationships']),'measures':len(measures),'report_pages':page_summary,'visuals':allvisuals,'microsoft_metadata_and_page_schema_validations':len(validated),'phase1_sql_benchmark_assertions':len(expected)+2,'expected_metrics_full_window_no_filters':result,'limitations':['Validation recomputed expected metrics directly from the CSVs, not by executing the M or DAX engines.','Report/visual schema URLs could not be downloaded in this environment; their structures were checked against compatible documented examples and fields/bounds checked locally.','Power BI Desktop is not available in the execution environment; actual rendering and refresh are pending manual Desktop validation.']}
(P/'QA_EXPECTED_RESULTS.json').write_text(json.dumps(qa,indent=2,ensure_ascii=False)+'\n')
