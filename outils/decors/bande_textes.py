#!/usr/bin/env python3
"""Tous les textes de la bande autour de l'appartement C, rangés par personnage, pour enregistrer les voix.
   python3 outils/decors/bande_textes.py sortie.md   (les numéros sont ceux des fichiers son : eric-01.mp3, laurent-12a.mp3…)"""
import re,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','public')
b=open(R+'/bande.js').read(); c=open(R+'/copains.js').read()
NOM={'ER':'Éric','DA':'Daniel','AR':'Arnaud','LA':'Laurent'}; F={'ER':'eric','DA':'daniel','AR':'arnaud','LA':'laurent'}
def bloc(s,a,z): i=s.index(a); return s[i:s.index(z,i+len(a))]
L=[]                                   # (qui, texte, moment, ton)
def prends(txt,moment,ton=''):
    for q,_,t in re.findall(r'\[(ER|DA|AR|LA), (")((?:[^"\\]|\\.)*)"\]',txt): L.append((q,t,moment,ton))
prends(bloc(c,'HANTE = ','REVENU = '),"Dans la cour, devant l'escalier C")
prends(bloc(b,'const REVEIL','const COM'),"Au réveil, sur le canapé")
prends(bloc(b,'const SYSTEME','const NOMP'),"Le système d'Arnaud (deux groupes)")
for t in re.findall(r'"(OK, je viens[^"]*)"',b):
    for q in('ER','DA','AR'): L.append((q,t,"Le système d'Arnaud (deux groupes)",''))
prends(bloc(b,'const demander' if 'const demander' in b else 'function demander','function groupe'),"Le système d'Arnaud (deux groupes)")
for q in('ER','DA','AR','LA'):
    for t in re.findall(r'"(Nous, on prend[^"]*|Bon… ben moi[^"]*)"',b): L.append((q,t,"Le système d'Arnaud (deux groupes)",''))
P=re.findall(r'\b(\w+): "((?:la|les|le) [^"]+)"',bloc(b,'const NOMP','RIENP')); P=[x for k,x in P if k!='bai']
M=lambda x:x[0].upper()+x[1:]
for x in P:
    L+= [('ER',f'Rien dans {x} !',"L'autre groupe crie de loin",'de loin'),('DA',f'On a tout retourné dans {x}. Rien !',"L'autre groupe crie de loin",'de loin'),('AR',f"{M(x)}, c'est fait. Pas de clé !","L'autre groupe crie de loin",'de loin'),('LA',f'Rien dans {x} ! On peut partir, maintenant ?',"L'autre groupe crie de loin",'de loin')]
for x in P:
    L+= [('ER',f'Hé ! Y a un truc qui brille, dans {x} !',"L'autre groupe a trouvé la clé",'de loin'),('DA',f'Venez ! La clé est dans {x} !',"L'autre groupe a trouvé la clé",'de loin'),('AR',f'La clé ! Elle est dans {x} !',"L'autre groupe a trouvé la clé",'de loin'),('LA',f'Vite ! La clé est dans {x} ! Vite vite vite !',"L'autre groupe a trouvé la clé",'de loin')]
prends(bloc(b,'const COM','const EVC'),"En visitant les pièces")
prends(bloc(b,'const EVC','const AH'),"Quand il se passe quelque chose")
prends(bloc(b,'const AH','const VAN'),"La Dame apparaît",'hurlé')
prends(bloc(b,'const VAN','const BLA'),"Les vannes sur la Dame")
prends(bloc(b,'const BLA','const APRES'),"En cherchant la clé")
prends(re.sub(r'dire\(\[\]\)','',b[b.index('function traine('):b.index('function revenant(')]),"Les enlèvements")
CR={'DA':'DANIEEEL !!!','ER':'ÉRIIIC !!!','AR':'ARNAUUUD !!!'}
for v,t in CR.items():
    for q in('ER','DA','AR','LA'):
        if q!=v: L.append((q,t,"On hurle le nom de celui qui part",'hurlé'))
L.append(('LA','{P} !!!',"Les enlèvements",'hurlé'))
for v,n in(('ER','ÉRIC'),('DA','DANIEL'),('AR','ARNAUD'),('LA','LAURENT')):
    for q in('ER','DA','AR','LA'):
        if q!=v and v!='LA': L.append((q,n+' !!! IL EST PLUS LÀ !!!',"L'autre groupe perd quelqu'un",'hurlé, de loin'))
prends(bloc(b,'const PLUS','const REV '),"L'autre groupe perd quelqu'un")
prends(bloc(b,'const APRES','function '),"Quand il manque quelqu'un, puis la clé et la fuite")
for n in('Éric','Daniel','Arnaud'):
    for q,t in(('LA',f"C'est… c'est {n} ! {n} ! Viens, on s'en va !"),('ER',f"{n} ? {n}, c'est toi ?"),('AR',f"{n} ! T'étais où ?!"),('DA',f"Hé, {n} ! T'es pas drôle, tu sais ?")):
        if NOM[q]!=n: L.append((q,t,"Le disparu est revenu, au bout du couloir",''))
prends(b[b.index("if (w.rev)"):b.index("if (w.rev)")+900],"Le disparu est revenu, au bout du couloir",'hurlé')
prends(c[c.index('REVENU = '):c.index('];',c.index('REVENU = '))+1],"Après la fin, en bas dans la cour")
vu=set(); O=["# Les voix de la bande : appartement C","","Un fichier son par ligne, nommé comme le numéro (exemple : `eric-01.mp3`). Quand une phrase dit le prénom du joueur, il y a deux versions : **a** pour Germain, **b** pour Olivier.","","Le petit mot entre parenthèses donne le ton. Rien = parlé normalement, plus ou moins inquiet.",""]
tot={}
for q in('ER','DA','AR','LA'):
    O+=[f"## {NOM[q]}",""]; n=0; mo=None
    for (w,t,m,ton) in L:
        if w!=q or (w,t) in vu: continue
        vu.add((w,t)); n+=1
        if m!=mo: O+=["",f"**{m}**",""]; mo=m
        T=t.replace('\\"','"'); s=f" *({ton})*" if ton else ''; k=f"{F[q]}-{n:02d}"
        if '{P}' in T: O+=[f"- `{k}a` {T.replace('{P}','Germain')}{s}",f"- `{k}b` {T.replace('{P}','Olivier')}{s}"]
        else: O.append(f"- `{k}` {T}{s}")
    tot[NOM[q]]=n; O.append("")
open(sys.argv[1],'w').write('\n'.join(O)); print(tot)
