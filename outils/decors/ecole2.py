# (10.584) Les deux entrées de l'école Chabrol, au 41, rue de Chabrol : la porte rouge de la maternelle, la porte bleue de l'élémentaire, la frise de la maternelle
#   python ecole2.py <dossier> [échantillons] [leger|compte|apercu]     Repère : comme commerces.py (ec_porte)
import os; _s = open(os.path.dirname(os.path.abspath(__file__))+'/commerces.py').read(); exec(_s[:_s.index("\ndef pharmacie()")])
_e = _s[_s.index("\ndef ecole()"):]; _e = _e[:_e.index("    G.objet(N('ec_fen'))")]
mat('e_rg', '#c03028'); mat('e_rg2', '#8f1f1c'); mat('e_bu', '#1f5fa8'); mat('e_bu2', '#17467e'); mat('e_cr', '#fff3d6')
for nom, a, b in (('e2_mat', 'e_rg', 'e_rg2'), ('e2_ele', 'e_bu', 'e_bu2')): exec(_e.replace('def ecole()', f'def {nom}()').replace("N('ec_porte')", f"N('{nom}')").replace("'c_por2'", f"'{b}'").replace("'c_por'", f"'{a}'"))
def frise():   # une ronde d'enfants découpés, comme on en peignait sur les écoles : bras dessus bras dessous
    G.objet(N('e2_fri')); lz(-1.28, 1.28, -.13, -.09, 0, .86, 'e_cr', .008); C = ('c_rg', 'c_bu', 'c_jn', 'c_vt', 'c_or2', 'c_vio')
    for i in range(6):
        x = -1.06+.425*i; m = C[i]; disq(x, -.134, .62, .075, 'c_bge' if i % 2 else 'c_ch', F_(14, 8)); jupe = i % 2
        G.add([(x-.05, -.134, .54), (x+.05, -.134, .54), (x+(.13 if jupe else .07), -.134, .26), (x-(.13 if jupe else .07), -.134, .26)], [np.array([[3, 2, 1, 0]])], m, L=9)
        for s in S2: plan(x+s*.045-.02, x+s*.045+.02, -.134, .08, .26, 'c_buf'); G.add([(x+s*.04, -.134, .52), (x+s*.04, -.134, .47), (x+s*.215, -.134, .40), (x+s*.215, -.134, .45)], [np.array([[0, 1, 2, 3][::s]])], m, L=9)
def tout(loin):
    global LOIN; LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; e2_mat(); e2_ele(); frise()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('ecole2', sols={n: None for n in G.objs}, vu=(), r_l=.05, clair=.18)
