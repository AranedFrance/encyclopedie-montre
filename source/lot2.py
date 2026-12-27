"""Lot 2 : France et Savoie (27/12/2026). Appelé par donnees.py."""
S=str.split
NOMS2='''Bâti
111|Pont de rouage|Tient les pivots supérieurs des roues.
126|Pont de roue de centre|Petit pont propre à la roue de centre.
Rouage
203|Roue intermédiaire|Relie le rotor au reste du rouage d'un mouvement à quartz.
206|Roue de centre percée|Roue de centre creuse, qui laisse passer l'axe de la seconde.
227/1|Roue de seconde au centre pour contre-pivot|Variante avec contre-pivot.
Minuterie
241|Chaussée additionnelle lanternée|Chaussée serrée à friction, portée par la minuterie.
245|Chaussée pour seconde au centre|Chaussée percée pour laisser passer la seconde.
247|Chaussée lanternée avec entraîneur|Mène les disques d'un affichage digital.
450/1|Renvoi avec pierre|Roue entre le pignon coulant et la minuterie, pivotée sur pierre.
469|Garde de roue des heures|Empêche la roue des heures de se soulever.
476|Ressort-friction de minuterie|Supprime le flottement de l'aiguille des minutes.
Échappement et réglage
342|Plaque à pierre pour seconde au centre|Palier supérieur de la roue de seconde au centre.
347|Contre-pivot inférieur de roue de moyenne|Limite le jeu et garde l'huile.
348|Contre-pivot inférieur d'ancre|Limite le jeu et garde l'huile.
711|Ancre montée pour contre-pivot inférieur|Variante de l'ancre avec contre-pivot.
715|Tige d'ancre pour contre-pivot inférieur|Variante de la tige avec contre-pivot.
730/1|Plateau évidé|Plateau allégé, qui reçoit l'impulsion de l'ancre.
3.829|Chaton combiné supérieur|Pierre et contre-pivot réunis dans une monture.
3.830|Chaton combiné inférieur|Pierre et contre-pivot réunis dans une monture.
Remontoir et mise à l'heure
423|Noyau de roue de couronne|Centre la roue de couronne.
560|Levier d'arrêt de seconde au centre|Arrête la seconde pendant la mise à l'heure.
Calendrier
2.543|Roue intermédiaire de quantième|Relie la roue des heures au mécanisme de date.
2.561/2|Étoile des jours, seconde version|Porte les noms des jours, pour l'autre disposition du guichet.
2.732|Bascule de déclenchement des jours|Fait sauter le jour d'un coup.
2.740/1|Plaque de maintien du calendrier|Couvre et tient le mécanisme jour et date.
2.740/2|Plaque de maintien du calendrier, seconde version|Couvre et tient le mécanisme jour et date.
9.565|Roue entraîneuse des heures|Fait avancer le disque des heures.
9.609|Garde du sautoir des heures|Tient le sautoir en place.
9.610|Sautoir des heures|Fait sauter l'heure d'un coup.
9.612|Ressort de sautoir des heures|Appuie sur le sautoir.
Remontage automatique
1.143|Masse oscillante|Tourne avec les gestes du poignet et arme le ressort.
Électricité et quartz
4.022|Entretoise de module électronique|Met le module à la bonne hauteur.
Pierres
603|Pierre de roue intermédiaire, dessus|Palier du pivot supérieur.
604|Pierre de roue intermédiaire, dessous|Palier du pivot inférieur.
605/1|Pierre de moyenne avec contre-pivot, dessus|Palier du pivot supérieur.
610/1|Pierre de seconde avec contre-pivot, dessus|Palier du pivot supérieur.
613|Plaque-palier de seconde au centre|Palier de la roue de seconde au centre.
614|Pierre de seconde au centre, dessous|Palier du pivot inférieur.
615/1|Pierre d'échappement avec contre-pivot, dessus|Palier du pivot supérieur.
616/1|Pierre d'échappement avec contre-pivot, dessous|Palier du pivot inférieur.
618|Pierre de renvoi|Palier du renvoi.
621/1|Pierre d'ancre avec contre-pivot, dessous|Palier du pivot inférieur.
630|Pierre de balancier, dessus|Palier du pivot supérieur.
631|Pierre de balancier, dessous|Palier du pivot inférieur.
2.901|Pierre de roue entraîneuse|Palier du calendrier.'''
def ajoute(c,C,D,F,VC,ps33,b56,j56):
    M,A,Q='Remontage manuel','Automatique','Quartz';FE='France Ébauches'
    J=lambda n:['17jewels, Lorsa '+n.upper().replace('-',' '),'https://17jewels.info/movements/l/lorsa/lorsa-'+n+'/']
    W=lambda n,t:['Watch Movements Archive, Lorsa '+t,'https://watch-movements-archive.com/watch-movement/lorsa-'+n+'/']
    ANN='Annemasse, Haute-Savoie'
    def L(id,nom,an,src,typ=M,**k): c('lorsa-'+id,nom,'Lorsa','France',an,typ,src,lieu=ANN,**k)
    hm='Heures, minutes';sc=hm+', seconde au centre'
    C[:]=[x for x in C if x['id']!='lorsa-p62']
    v57=(1957,None,'Vers 1957','b')
    L('p62','P 62',v57,[W('p62','P62'),J('p62'),['Caliber Corner, Lorsa P62','https://calibercorner.com/lorsa-caliber-p62']],lig='10 ½',d=23.7,h=4.38,f=18000,r='15 à 22',pr=44,fn=sc,ech='Ancre',choc='Antichoc S65, Antichoc 102, Incabloc ou Ruby-Shock',hist="Base de la famille P (P 72, P 75, P 76). Monté sous de nombreuses marques, dont Rodex, Clyda, Vog et Dilecta. Fiche technique d'origine de 1957, présent au catalogue Flume de 1962.",note="Caliber Corner le situe dans les années 1960, à partir des montres rencontrées.")
    L('p72','P 72',v57,[W('p62-2','P72')],lig='11 ½',f=18000,r='17',pr=44,fn=sc,ech='Ancre',choc='Incabloc, Antichoc S65 ou Antichoc 102',hist="Version en 11 ½ lignes de la famille du P 62. Fiche technique d'origine de 1957, présent au catalogue Flume de 1962.")
    L('p75','P 75',v57,[W('p75','P75')],lig='11 ½',f=18000,r='17',pr=44,fn=sc+', date',ech='Ancre',choc='Incabloc, Antichoc S65 ou Antichoc 102',hist="Version à date de la famille du P 62. Fiche technique d'origine de 1957.",note='La page source donne aussi 10 ½ lignes dans son titre.')
    v74=(1974,None,'Vers 1974','b')
    L('p75a','P 75 A',v74,[W('p75-a','P75 A'),J('p75a')],lig='11 ½',d=25.9,f=21600,r='17',fn=sc+', date',ech='Ancre',choc='Antichoc S65, Antichoc 102, Incabloc ou Rufa-Anti-Shock',hist="Évolution du P 75 : cadence relevée, porte-piton mobile et correction rapide de la date. Fiche technique d'origine de 1974, encore cité en 1984.")
    L('p75a-oto','P 75 A OTO',v74,[W('p75-a-oto','P75 A OTO')],A,lig='11 ½',f=21600,r='22 ou 25',fn=sc+', date',ech='Ancre',choc='Antichoc S65',hist="Version automatique du P 75 A. Le mouvement porte seulement la marque P75 A sous le balancier.")
    L('p76','P 76',(None,None,'','c'),[J('p76')],A,lig='11 ½',f=21600,r='22',fn=sc+', jour, date',ech='Ancre',choc='M.T. Antichoc',hist="Automatique à excentrique, construit sur la base du P 62.",note="Le Watch Movements Archive distingue un P 76 et un P 76 OTO ; l'exemplaire décrit ici est automatique.")
    L('14','14',(None,None,'','c'),[J('14')],lig='5 ¾ × 8 ¾',f=18000,r='17',ech='Ancre',choc='Incabloc ou Antichoc S65',hist='Mouvement de forme pour montre de dame, présent au catalogue Flume de 1962.')
    L('81','81',(1975,1982,'Milieu des années 1970 au début des années 1980','b'),[J('81')],lig='6 ¾ × 8',dim='15,2 × 17,9 mm',f=21600,r='17',fn=sc,ech='Ancre',choc='Rufa-Anti-Shock',hist="Mouvement de dame. La seconde au centre est menée par une roue de transmission volante, sensible à la poussière : un frottement fait chuter l'amplitude.")
    L('82','82',(1975,1982,'Milieu des années 1970 au début des années 1980','b'),[J('82')],lig='8 ¾',d=19.3,f=21600,r='17',fn=sc,ech='Ancre',choc='Antichoc 102',hist='Mouvement de dame, seconde au centre indirecte comme le 81. Cliquet en deux parties, délicat à remonter.')
    L('8f','8 F',(1970,None,'Vers 1970','b'),[J('8f')],lig='6 ¾ × 8',dim='15,15 × 17,8 mm',f=21600,r='17',ech='Ancre',choc='Antichoc S65 ou Novodiac',hist="Mouvement de dame. Fiche technique de 1970. Roue d'échappement visible côté cadran.")
    L('8fa','8 FA',(1977,None,'Attesté en 1977','b'),[J('8fa')],lig='6 ¾ × 8',f=21600,r='17',ech='Ancre',choc='Antichoc 102 ou 108',hist='Suite directe du 8 F.')
    L('8fb','8 FB',(1977,1982,'Fin des années 1970 ou début des années 1980','b'),[J('8fb')],lig='6 ¾ × 8',dim='15,2 × 17,9 mm',f=21600,r='17',ech='Ancre',choc='Rufa-Anti-Shock',hist='Modification du 8 FA, avec un entourage supplémentaire des trous côté cadran.')
    L('237bc','237 BC',(1950,1959,'Années 1950','b'),[J('237bc')],lig='10 ½',d=23.3,h=4.0,f=18000,r='15',fn=hm+', petite seconde à 6 h, date et jour par aiguilles',ech='Ancre',choc='Aucun',hist='Construit sur la base du 237 B, avec une roue de date de 31 dents au centre.')
    L('238','238',(1961,None,'Vers 1961','b'),[W('238','238')],lig='10 ½ ou 11 ½',f=18000,r='17',pr=34,fn=hm+', petite seconde',ech='Ancre',choc='Aucun',hist="Porte-piton fixe. Figure dans l'encyclopédie Bestfit de 1961. Famille : 238 C (date par aiguille), 238 G (date), 238 A, 238 AG et 238 ADI (affichage digital).")
    L('238a','238 A',(1962,None,'Vers 1962','b'),[W('238a','238A'),J('238a')],lig='10 ½ ou 11 ½',f=18000,r='17',pr=34,fn=hm+', petite seconde',ech='Ancre',choc='Aucun ou Incabloc, selon les exemplaires',hist="Se distingue du 238 par son porte-piton mobile. Présent au catalogue Flume de 1962. Le logo Lorsa et la référence sont gravés sous le balancier.",note="Sources contradictoires sur la cadence : 18 000 alternances par heure pour Watch Movements Archive, valeur retenue car commune aux 238 et 238 AG ; 21 600 pour 17jewels, qui donne aussi 11 lignes. Les deux s'accordent sur l'échappement à ancre, et non à chevilles. À mesurer au chronocomparateur avant tout réglage.")
    L('238ag','238 AG',(None,None,'','c'),[W('238ag','238AG')],lig='11 ½',f=18000,r='17',pr=34,fn=hm+', petite seconde, date',ech='Ancre',choc='M.T. Antichoc',hist='238 A avec date.')
    L('514a','514 A',(1970,1974,'Début des années 1970','b'),[J('514a')],lig='5 ¼ × 8 ½',dim='12,5 × 19 mm',f=18000,r='17 ou 21',ech='Ancre',choc='Ruby-Shock ou Rufa-Anti-Shock',hist='Mouvement de forme pour montre de dame, préparé côté cadran pour recevoir des contre-pivots.')
    d68=D('IM25005352')
    c('femga-68','68','Femga','France',(1950,1959,'Années 1950','b'),M,[d68],lieu=ANN,lig='5 ½ × 6 ¾',hist="Mouvement de dame de la Fabrique d'ébauches de montres du Genevois. Repris par France Ébauches sous la référence FE 68 après la fusion de 1967. Le site d'Annemasse ferme en 1968.")
    p68=S('100 105 110 121/3 125 182 195 201 210 220 240 250 260 307 401 407 410 415 420 422 425 430 435 440 443 445 450 705 710 714 721 728 730/1 770 3.618 3.619 5.105 5.110 5.121/3 5.125 5.415 5.420 5.443 5.445 5.738 5.750')
    c('fe-68','FE 68',FE,'France',(1973,None,'Attesté en 1973','b'),M,[d68,F('FE_68.pdf','Fiche technique France Ébauches 68')],lig='5 ½ × 6 ¾',dim='13 × 15,55 mm',h=3.72,f=21600,r='15 à 21',fn=hm,ech='Ancre',hist="Ancien Femga 68, d'Annemasse, continué par France Ébauches.",p=p68)
    c('fe-68-a','FE 68-A',FE,'France',(1980,None,'Attesté en 1980','b'),M,[d68,F('FE_68-A.pdf','Fiche technique France Ébauches 68 A')],lig='5 ½ × 6 ¾',dim='13 × 15,55 mm',h=3.72,f=21600,r='17',fn=hm,ech='Ancre',choc='Incabloc et Epsilon 102',hist='Modification du FE 68. Angle de levée de 52°.',note='Liste convertie depuis la numérotation à cinq chiffres de la fiche.',p=[x for x in p68 if x not in('714','3.618','3.619','5.121/3','5.443')]+S('380 381 5.121'))
    f81=F('FE_8121_8122_8126.pdf','Fiche technique France Ébauches 8121, 8122, 8126 (1980)')
    p81=S('100 110 465 4.000 2.740 2.564 4.929 4.211 4.046 4.401 203 210 227 260 255 242 453 407 2.556 405 435 443 445 2.539 2.576 2.566 560 440 4.022 2.557/1 929 5.101 5.102 5.110 5.465 54.000 52.740 54.401 5.443 5.445 5.750 603 604 605 612')
    for n,fn,h,x in (('8121',', date',4.5,[]),('8122',', jour, date',4.95,S('145 2.784 255/1 2.561/1')),('8126',', mois, date',4.95,S('145 2.562/1'))):
        c('fe-'+n,'FE '+n,FE,'France',(1980,None,'Attesté en 1980'+(' et 1983' if n=='8121' else ''),'b'),Q,[f81]+([D('IM25005369')] if n=='8121' else []),lig='11 ½',d=26,h=h,hz=32768,r='6',fn=sc+fn,hist="Quartz avec arrêt de la seconde. Production assez courte. Le 8121 partage des pièces avec l'automatique FE 4611.",p=p81+x)
    m=[x for x in ps33]
    f31=F('FE-Jeambrun_JEJ_PS-31_PS-32.pdf','Fiche technique Jeambrun PS 31, PS 32')
    p31=[x for x in ps33 if not x.startswith(('2.','52.'))]+S('250 601 602 605 605/1 606 610 610/1 611 615 615/1 616 616/1 620 621 630 631')
    for n,l,d in (('31','10 ½',23.7),('32','11 ½',26)):
        c('jeambrun-ps'+n,'PS '+n,'Jeambrun','France',(None,None,'','c'),M,[f31],lig=l,d=d,h=3.8,f=18000,r='15 ou 21',fn=hm+', petite seconde',ech='Ancre',hist="Fabriqué à Maîche avant la fusion de 1967 dans France Ébauches.",p=p31)
    c('jeambrun-ps32c','PS 32 C','Jeambrun','France',(None,None,'','c'),M,[F('FE-Jeambrun_JEJ_PS-32-C.pdf','Fiche technique Jeambrun PS 32 C')],lig='11 ½',d=26,h=4.35,f=18000,r='15 à 21',fn=hm+', petite seconde, date',ech='Ancre',hist='PS 32 avec date à changement instantané et correction rapide.',p=[x for x in ps33 if x not in('2.527','2.561/1')])
    p26=S('100 105 110 121 121/1 121/2 121/3 125 126 182 195 206 210 217 227 227/1 245 255 260 301 307 311 330 334 336 337 340 346 347 348 401 407 410 415 420 422 425 430 435 440 443 445 450 462 702 705 710 711 714 715 721 723 728 730 770 5.101 5.105 5.110 5.121 5.125 5.126 5.311 5.330 5.334 5.336 5.337 5.340 5.346 5.347 5.348 5.415 5.420 5.425 5.443 5.445 5.462 5.738 5.750 601 602 605 605/1 606 610 610/1 611 613 615 615/1 616 616/1 620 621 621/1 630 631')
    for n,l,d in (('23 D','10 ½',23.7),('26 D','11 ½',26)):
        c('jeambrun-'+n.replace(' ','').lower(),n,'Jeambrun','France',(None,None,'','c'),M,[F('FE-Jeambrun_JEJ_23-D_26-D.pdf','Fiche technique Jeambrun 23 D, 26 D')],lig=l,d=d,h=4.5,f=18000,r='15 à 21',fn=sc,ech='Ancre',hist='Fabriqué à Maîche avant la fusion de 1967 dans France Ébauches.',p=p26)
    c('jeambrun-26dc','26 DC','Jeambrun','France',(None,None,'','c'),M,[F('FE-Jeambrun_JEJ_26-DC.pdf','Fiche technique Jeambrun 26 DC')],lig='11 ½',d=26,h=4.5,f=18000,r='15 à 21',fn=sc+', date',ech='Ancre',hist='26 D avec date.',p=p26+S('2.535 2.543 2.556 2.557/1 2.575 2.576 52.535 52.576'))
    fa=F('FE_140-A_140-1B_140-2A_140-1AD.pdf','Fiche technique France Ébauches 140 A, 140-1 B, 140-2 A, 140-1 AD')
    fc=F('FE_140-C_140-1C_140-2C.pdf','Fiche technique France Ébauches 140 C, 140-1 C, 140-2 C')
    pa=S('100 105 110 121/3 125 163/1 182 195 201/1 210 227 240 243 255 260 307 380 381 401 407 410 415 420 422 425 430 435 440 443 445 450/1 476 705 710 714 721 728 730 770 5.101 5.102 5.105 5.110 5.121 5.125 5.415 5.420 5.425 5.445 5.738 5.750 601 602 605 606 610 615 616 618 620 621')
    dt=S('2.556 2.557/1 2.558 2.575 2.576 2.740 52.740');dj=S('145 255/1 2.556 2.557/1 2.558 2.561/1 2.561/2 2.573 2.575 2.576 2.577 2.740/1 2.740/2 52.740')
    def K(n,fn,h,src,p,an=(None,None,'','c'),**k): c('fe-'+n.lower(),'FE '+n,FE,'France',an,M,src,lig='11 ½',d=26,h=h,f=21600,r='17',fn=fn,ech='Ancre',p=p,**k)
    pc=[x for x in pa if x not in('714','5.425','5.445','5.738','5.750')]
    fin=(1975,2009,'Dernier quart du XXe siècle ou début du XXIe','b')
    K('140-A',sc,4.03,[fa],pa,hist='Première évolution du FE 140.')
    K('140-1B',sc+', date',4.54,[fa],pa+dt,hist='FE 140-A avec date.')
    K('140-1AD',hm+' sur disques, heure sautante, date',6.03,[fa],pa+dt+S('145 247 9.454 9.456 9.565 9.609 9.610 9.612 59.565 59.609'),hist='Affichage digital à heure sautante sur la base du FE 140.')
    K('140-1C',sc+', date',4.56,[fc,D('IM25005353')],pc+dt,fin,hist='FE 140-C avec date.')
    K('140-2C',sc+', jour, date',4.9,[fc,D('IM25005353')],pc+[x for x in dj if x!='145'],fin,hist='FE 140-C avec jour et date, guichet commun ou séparé.')
    f46=F('FE_4601-A_4602-A.pdf','Fiche technique France Ébauches 4601 A, 4602 A')
    p46=S('100 105 110 121/3 125 163/1 182 195 201/1 210 227 255 260 307 380 381 401 407 410 415 420 422 425 430 435 440 443 445 453 465 705 710 721 728 730 771 2.539 2.556 2.557/1 2.564 2.566 2.575 2.576 2.740 5.101 5.102 5.105 5.110 5.121 5.125 5.415 5.420 5.443 5.445 5.465 5.738 5.750 52.740 601 602 605 606 612 615 616 620 621 2.901')
    s77=(1977,None,'À partir de septembre-octobre 1977','a')
    K('4601-A',sc+', date',3.91,[f46,D('IM25005308')],p46,s77,hist='Évolution du FE 4601.')
    K('4602-A',sc+', jour, date',4.55,[f46,D('IM25005308')],p46+S('145 255/1 2.561/1 2.577'),s77,hist='Évolution du FE 4602.')
    p90=S('100 105 110 121/1 121/2 121/3 125 126 182 195 206 210 227 245 255 260 301 307 311 330 336 342 346 401 407 410 415 420 423 425 430 435 440 443 445 450 702 705 710 714 721 723 728 730 730/1 770 5.101 5.105 5.110 5.121 5.125 5.311 5.330 5.336 5.346 5.415 5.423 5.425 5.443 5.445 5.738 5.750 605 606 612 615 616 620 621 630 631')
    V='Fabriqué à Villers-le-Lac (Doubs).'
    c('parrenin-hp90','HP 90 et HP 901','Parrenin','France',(None,None,'','c'),M,[F('Parrenin_HP_90_901.pdf','Fiche technique Parrenin HP 90, HP 901')],lig='10 ½ ou 11 ½',dim='23,7 ou 26 mm',h=5.05,f=18000,r='15 à 17',fn=sc,ech='Ancre',hist=V,note='Épaisseur mesurée sur le pont ; la hauteur maximale est illisible sur le scan.',p=p90)
    p60=S('100 105 110 121 121/1 121/3 125 163 182 195 201 210 227 241 243 260 301 307 311 330 401 407 410 415 420 422 425 430 435 440 443 445 450 469 710 714 721 723 728 730 770 5.101 5.105 5.110 5.121 5.125')
    for n,l,d in (('60-A','11 ½',26),('601-A','13',29.4)):
        c('parrenin-hp'+n.lower(),'HP '+n,'Parrenin','France',(None,None,'','c'),M,[F('Parrenin_HP_60-A_601-A.pdf','Fiche technique Parrenin HP 60 A, HP 601 A')],lig=l,d=d,h=4.2,f=18000,r='17' if n=='601-A' else None,fn=sc,ech='Ancre',hist=V,note='Liste de pièces partielle : la fin de la fiche est mal lue.',p=p60)
    p40=S('100 105 110 121/1 121/3 125 182 195 201 210 224 250 260 301 307 380 381 401 407 410 415 420 423 425 430 435 440 443 445 450 705 710 714 721 728 730/1 770 3.829 3.830 5.101 5.105 5.110 5.121 5.125 5.415 5.423 5.425 5.443 5.445 5.738 5.750 601 602 605 606 610 611 615 616 620 621')
    fx=F('Parrenin_HP_X-40_X-401.pdf','Fiche technique Parrenin HP X 40, X 401')
    c('parrenin-hpx40','HP X 40','Parrenin','France',(1970,None,'Vers 1970','b'),M,[fx,D('IM25005346')],lig='18',d=40.75,h=5.0,f=18000,r='16',fn=hm+', petite seconde (montre de gousset)',ech='Ancre',hist="Évolution du HP 40, dont une partie des pièces change.",p=p40)
    c('parrenin-hpx401','HP X 401','Parrenin','France',(1970,None,'Vers 1970','b'),M,[fx],d=40.75,h=6.1,f=18000,fn=hm+', petite seconde, date (montre de gousset)',ech='Ancre',hist='HP X 40 avec date et correction rapide.',note='Date reprise du HP X 40, décrit sur la même fiche.',p=p40)
    fe=F('FE_233-68E_233-69E_233-70E_233-72E_PT.pdf','Planche technique France Ébauches 233/68 E à 233/72 E (1977)')
    for n,l,d,h,fn in (('68-E','10 ½ ou 11 ½',23.7,3.75,', petite seconde'),('69-E','11 ½',26,4.26,', petite seconde, date'),('70-E','11 ½',26,4.6,', jour, date'),('72-E','10 ½',23.7,4.26,', petite seconde, date')):
        c('fe-233-'+n.lower(),'FE 233-'+n,FE,'France',(1977,None,'Attesté en 1977','b'),M,[fe]+([D('IM25005351')] if n in('68-E','69-E') else []),lig=l,d=d,h=h,f=18000,r='17',fn=hm+fn,ech='Ancre',hist='Descendant du VC 233 de Cupillard. La variante E-21 bat à 21 600 alternances par heure.',**({'pr':36} if n in('68-E','69-E') else {}),**({'note':'Existe aussi en 26 mm, à la même épaisseur.'} if n=='68-E' else {}))
    f55=F('FE_55-B21_55-BD.pdf','Fiche technique France Ébauches 55 B 21, 55 B D')
    p55=S('100 105 110 121/1 121/3 125 182 195 201 210 220 240 250 260 301 307 380 381 401 407 410 415 420 422 425 430 435 440 443 445 450 705 710 714 721 723 728 730 770 3.618 3.619 5.105 5.110 5.121 5.125 5.415 5.420 5.443 5.445 5.738 5.750 601 602 605 606 610 611 615 616 620 621')
    c('fe-55-b21','FE 55 B 21',FE,'France',(None,None,'','c'),M,[f55],dim='12,8 × 19,6 mm',h=4.0,f=21600,r='15 à 17',fn=hm,ech='Ancre',hist='Mouvement de forme pour montre de dame.',p=p55)
    c('fe-55-bd','FE 55 B D',FE,'France',(None,None,'','c'),M,[f55],dim='12,8 × 19,6 mm',f=21600,r='15 à 17',fn=hm+' sur disques (affichage digital)',ech='Ancre',hist='Version digitale du 55 B.',p=p55+S('145 9.454 9.456'))
    c('cattin-c66-base','C 66','Cattin (Mortima)','France',(None,None,'','c'),M,[F('Cattin_C_66.pdf','Fiche technique Cattin C 66')],lig='10 ½ ou 11 ½',dim='23,7 ou 26 mm',h=3.95,f=18000,r='15',fn=sc,ech='Ancre à goupilles (type Roskopf)',hist='Fabriqué à Morteau (Doubs).',p=S('100 105 111 121/1 125 136 182 195 201/1 210 227 243 250 260 301 334 380 381 401 407 410 415 434 435 443 445 770 790 792 793 797 799 5.105 5.110 5.121 5.125 5.415 5.445 601 602 605 606 612 614 615 616 620 621 630 631'))
    # listes de pièces ajoutées aux fiches du lot 1
    B={x['id']:x for x in C}
    dp='Certains intitulés sont décalés sur le scan : les numéros sont ceux de la fiche, les noms viennent de la nomenclature commune.'
    p36=S('100 105 110 121/3 125 163/1 182 195 201/1 210 227 255 260 307 336 380 401 407 410 415 420 422 425 430 435 440 443 445 450 462 704 710 714 721 728 730 770 5.101 5.105 5.110 5.121 5.125 5.336 5.415 5.420 5.425 5.443 5.445 5.462 5.738 5.750 601 602 605 606 612 615/1 616 620 621')
    q2=S('2.535 2.543 2.556 2.557/1 2.573 2.575 2.576 2.577 2.632 2.732 2.740 52.535 52.543 52.632 52.740')
    p361=[x for x in p36 if x!='770']+S('771 1.134 1.143 1.426 1.481 1.482 1.488 1.491 1.496 1.513 51.134 51.491 51.496 51.513')
    q1=S('2.535 2.543 2.556 2.557/1 2.575 2.576 2.632 52.535 52.543 52.632')
    for i,p in (('fe-3600',p36),('fe-3602',p36+q2),('fe-3610',p361),('fe-3611',p361+q1),('fe-3612',p361+q2+S('145 207 2.561/1'))): B[i].update(p=p,note=dp)
    B['fe-3601']['note']='Les pièces du calendrier de cette version ne sont pas lisibles séparément sur la fiche ; voir la liste du FE 3600 pour la base.'
    B['lip-r148'].update(p=S('100 117 121/3 126/1 210 227 242 255 260 307 380 381 404 405 407 435 440 443 445 450 462 473 721 4.020 4.035 4.045 4.083 4.095 4.160 4.175 4.330 4.335 4.360 4.365 4.929 5.445 5.462 5.750 54.035 54.160 54.400 605 606 612 615 616 620 621'),note='Les sources se contredisent sur les rubis : 13 gravés sur l\'exemplaire du dossier, 14 sur la fiche technique. '+dp+' Liste partielle.')
    B['fe-140-2a'].update(p=pa+dj);B['fe-140-2a']['src'].append(fa)
    B['fe-140-c'].update(p=pc);B['fe-140-c']['src'].append(fc)
TODO2=S('Lorsa~P~62~A Lorsa~P~72~A Lorsa~200 Lorsa~237 Lorsa~237~A Lorsa~237~B Lorsa~238~C Lorsa~238~G Lorsa~238~ADI Lorsa~514 Lorsa~651 Lorsa~652 Lorsa~653 mouvements~Crettiez~(Cluses) autres~calibres~Femga~(Annemasse)')
TODO2=[x.replace('~',' ') for x in TODO2]
