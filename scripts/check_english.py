"""Sanity check: how often do the English terms appear at all in Somali web text?"""
from collections import Counter, defaultdict
from multiprocessing import Pool
from corpora import chunks, read
T=["artificial intelligence","machine learning","deep learning","neural network","algorithm","training data","language model","chatbot","machine translation","speech recognition","facial recognition","computer vision","generative ai","deepfake","cybersecurity","social media","climate change","garaad gacmeed","garaadka gacmeed","sirdoonka macmal","sirdoon macmal","garaadka macmal","caqliga macmal","garaad macmal"]
def w(u):
    c=Counter(); n=0; s=defaultdict(set); ex=[]
    for t,d in read(u):
        n+=1; l=t.lower()
        for x in T:
            if x in l:
                c[x]+=1; s[x].add(d)
                if x=="machine learning" and len(ex)<1:
                    i=l.find(x); ex.append(t[max(0,i-120):i+120].replace("\n"," "))
    return u[0],n,c,s,ex
if __name__=="__main__":
    N=Counter(); C=defaultdict(Counter); S=defaultdict(set); E=[]
    with Pool(10) as p:
        for k,n,c,s,ex in p.imap_unordered(w,chunks()):
            N[k]+=n; C[k]+=c; E+=ex
            if k=="fineweb2":
                for x,v in s.items(): S[x]|=v
    print(dict(N))
    print(f"{'term':26}{'v1 docs':>9}{'fw2 docs':>9}{'fw2 sites':>10}{'wiki':>6}{'qor':>5}")
    for x in T: print(f"{x:26}{C['somaliweb_v1'][x]:9}{C['fineweb2'][x]:9}{len(S[x]):10}{C['wikipedia'][x]:6}{C['qor'][x]:5}")
    print(*E[:6],sep="\n- ")
