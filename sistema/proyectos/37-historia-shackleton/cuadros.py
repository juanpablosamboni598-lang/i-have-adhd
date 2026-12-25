import json,sys
sys.path.insert(0,'/home/user/i-have-adhd/sistema/engine/motor')
from compositor import Compositor
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
D=json.load(open('sh.json'))
def u(t): return Image.fromarray(Compositor(1080,1920,[c for c in D['capas'] if c['t0']<=t<c['t1']],24,1.0,(0,0,0)).render(t)).resize((324,576))
if __name__=='__main__':
    T=[float(a) for a in sys.argv[2:]]
    with P(4) as e: I=list(e.map(u,T))
    n=7;S=Image.new('RGB',(n*328,(-(-len(I)//n))*580),(200,0,80));[S.paste(m,((i%n)*328,(i//n)*580)) for i,m in enumerate(I)];S.save(sys.argv[1],quality=90)
