"""Only synthetic sets. Run with Python 3."""
import json
viewers=set(range(1,101))
reachable=set(range(1,81))
received=set(range(1,21))|set(range(101,1081))
orders={i:60 for i in range(1,21)}
def ratio(a,b):return a/b if b else None
def check(times):
    hits=len(viewers&received)
    ontime=sum(i in received and times.get(i)!=None and times[i]<t for i,t in orders.items())
    unknown=sum(times.get(i)==None for i in orders)
    return dict(delivered=len(received),original=ratio(hits,len(viewers)),reachable=ratio(len(reachable&received),len(reachable)),before=ontime,late=len(orders)-ontime-unknown,unknown=unknown)
cases={k:check({i:t for i in orders}) for k,t in [('early',59),('late',61),('unknown',None)]}
assert all((r['delivered'],r['original'],r['reachable'])==(1000,.2,.25) for r in cases.values())
assert cases['early']['before']==cases['late']['late']==cases['unknown']['unknown']==20
assert ratio(1,0) is None
print(json.dumps(cases,indent=2))
