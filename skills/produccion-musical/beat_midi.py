import json, random
random.seed(9)
BPM=140
# estructura en compases (124 compases a 140 BPM = 3:32.6)
S=[("intro",8),("verso1",16),("pre1",8),("estribillo1",16),("verso2",16),("pre2",8),("estribillo2",16),("puente",8),("estribillo3",16),("outro",12)]
sec={};b=0
for n,l in S: sec[n]=(b,l); b+=l
TOTAL=b
# progresión Am F C G (i VI III VII), 2 compases cada acorde
ROOT={"Am":57,"F":53,"C":48,"G":55}
CH={"Am":[57,60,64],"F":[53,57,60],"C":[48,52,55],"G":[55,59,62]}
prog=["Am","F","C","G"]
def chord_at(bar): return prog[(bar//2)%4]
T={k:[] for k in ["Bateria","808","Acordes","Melodia","Pluck","FX"]}
def n(t,p,s,l,v): T[t].append({"pitch":p,"start_bars":round(s,4),"length_bars":round(l,4),"velocity":v})
def drums(start,l,full=True,half=True):
    for bar in range(start,start+l):
        o=bar
        # kick
        for st in ([0,0.375,0.625] if full else [0]): n("Bateria",36,o+st,0.1,0.9 if st==0 else 0.7)
        if bar%2==1 and full: n("Bateria",36,o+0.875,0.1,0.65)
        # snare/clap half-time en el 3er pulso
        n("Bateria",38,o+0.5,0.1,0.95); n("Bateria",39,o+0.5,0.1,0.7)
        # hats 1/8 con tresillos cada 4 compases
        for i in range(8):
            n("Bateria",42,o+i/8,0.05,0.5+(0.2 if i%2==0 else 0)+random.uniform(-.05,.05))
        if bar%4==3 and full:
            for i in range(6): n("Bateria",42,o+0.75+i/24,0.03,0.55+i*0.06)
        if bar%4==3: n("Bateria",46,o+0.9375,0.06,0.6)
def bass(start,l):
    for bar in range(start,start+l):
        r=ROOT[chord_at(bar)]-12
        n("808",r,bar,0.4,0.95)
        n("808",r,bar+0.5,0.3,0.85)
        if bar%2==1: n("808",r+(7 if chord_at(bar) in("Am","C") else 5),bar+0.75,0.2,0.8)
def pads(start,l,vel=0.5):
    for bar in range(start,start+l,2):
        for p in CH[chord_at(bar)]: n("Acordes",p+12,bar,1.95,vel)
def pluck(start,l):
    for bar in range(start,start+l):
        c=CH[chord_at(bar)]
        for i,st in enumerate([0,0.1875,0.375,0.5625,0.75,0.875]):
            n("Pluck",c[(i*2)%3]+24,bar+st,0.12,0.55-0.04*(i%3))
MOT=[[0,2,4,2],[4,5,4,2],[0,4,7,5],[4,2,0,-1]] # motivo propio por grados de la escala
SC=[0,2,3,5,7,8,10]  # La menor natural
def scale_note(deg,base=69): 
    o,d=divmod(deg,7); return base+12*o+SC[d]
def lead(start,l,vel=0.75):
    for k,bar in enumerate(range(start,start+l)):
        m=MOT[(bar//1)%4]
        for i,deg in enumerate(m):
            n("Melodia",scale_note(deg+(0 if k%8<4 else 1)),bar+i*0.25,0.2,vel-0.05*(i%2))
def fx(bar,kind):
    if kind=="riser":
        for i in range(8): n("FX",84+i,bar-1+i/8,0.125,0.4+i*0.06)
    else: n("FX",36,bar,0.5,1.0)
# arreglo
for name,(s,l) in sec.items():
    if name=="intro": pads(s,l,0.45); pluck(s+4,4)
    elif name in("verso1","verso2"): drums(s,l,full=False); bass(s,l); pads(s,l,0.35)
    elif name in("pre1","pre2"): drums(s,l,full=True); pads(s,l,0.5); pluck(s,l); fx(s+l,"riser")
    elif name.startswith("estribillo"): drums(s,l); bass(s,l); pads(s,l,0.5); pluck(s,l); lead(s,l); fx(s,"hit")
    elif name=="puente": pads(s,l,0.55); lead(s,l,0.6); bass(s+4,4)
    elif name=="outro": pads(s,l,0.4); pluck(s,l//2); drums(s,4,full=False)
spec={"bpm":BPM,"output_path":"/Volumes/EXT/Música/Beats Claude/beat-inspirado-carta9_140bpm_Am.mid",
 "tracks":[{"name":"Bateria","channel":9,"notes":T["Bateria"]},{"name":"808","channel":1,"notes":T["808"]},{"name":"Acordes","channel":2,"notes":T["Acordes"]},{"name":"Melodia","channel":3,"notes":T["Melodia"]},{"name":"Pluck","channel":4,"notes":T["Pluck"]},{"name":"FX","channel":5,"notes":T["FX"]}]}
json.dump(spec,open("/tmp/flmcp/spec.json","w"))
print("compases",TOTAL,"duración",TOTAL*4*60/BPM,"s",{k:len(v) for k,v in T.items()})
