# les deux mannequins d'adulte (homme, femme) : la taille et l'ampleur des habits
import os; N=os.environ['Q']; HAUT=1.72; ECART=.26
P=dict(homme=dict(sexe='male',vis={}),femme=dict(sexe='female',vis={}))[N]
HAB=dict(homme=dict(g=.014,m=.012,am=1.06,am2=1.10,bas=.055,pg=.015),femme=dict(g=.012,m=.009,am=1.04,am2=1.08,bas=.045,pg=.011))[N]
TETE=1.
