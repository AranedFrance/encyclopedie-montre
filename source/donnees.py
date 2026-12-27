"""Données de l'encyclopédie. Lancer : python3 donnees.py ; écrit ../site/calibres.json et ../site/pieces.json
Règle : une valeur sans source reste absente (elle s'affiche « à trouver »)."""
import json, re, os
P='https://patrimoine.bourgognefranchecomte.fr/'
D=lambda n:[f'Inventaire du patrimoine, dossier {n}',P+'dossier/pdf/'+n]
F=lambda f,t:[t,P+'documents/'+f]
VC=[ 'Inventaire du patrimoine, dossier IM25005350',P+'dossiers-inventaire/mecanisme-dhorloge-mouvement-de-montre-mecanique-cupillard-vc-233']
G140=['Inventaire du patrimoine, dossier IM25005284','https://gertrude-d.bourgognefranchecomte.fr/dossier/pdf/cdc97703-1142-4715-8782-1a15813b919d/mecanisme-d-horloge-mouvement-de-montre-mecanique-france-ebauches-fe-140.pdf']
f36=F('FE_3600_3601_3602.pdf','Fiche technique France Ébauches 3600, 3601, 3602')
f361=F('FE_3610_3611_3612.pdf','Fiche technique France Ébauches 3610, 3611, 3612')
f46=F('FE_4601_4602_4611_4612.pdf','Bulletin France Ébauches n° 22, février 1977')
f46a=F('FE_4611-A_4612-A.pdf','Fiche technique France Ébauches 4611-A, 4612-A')
f56=F('FE_5601_5602_5606_5611_5612_5616.pdf','Fiche technique France Ébauches 5601 à 5616')
f233=F('FE_233-60_233-66_233-67A.pdf','Fiche technique France Ébauches 233/60, 233/66, 233/67A')
fcrc=F('CRC_860_862_863.pdf','Fiche technique Montres Esperanto CRC 860, 862, 863')
f70=F('FE_7020_7021_7022_7120_7121_7122_7220_7221_7222_7228.pdf','Fiche technique France Ébauches 7020 à 7228')
MO='https://monochrome-watches.com/'; WW='https://wornandwound.com/'
rond=['René Rondeau, mouvements Hamilton Electric','https://www.rondeau.net/movements.html']
acc=['Electric Watches, données techniques Accutron','https://electric-watches.co.uk/makers/accutron/technical-information']
c11=['Monochrome, histoire du Calibre 11',MO+'calibre-11-history-iconic-movement-and-its-evolution-in-depth/']
sk=['Worn & Wound, calibres Seiko et Citizen',WW+'chronography-10-three-excellent-vintage-calibers-seiko-citizen/']
cc6=['Caliber Corner, Seiko 6139B','https://calibercorner.com/seiko-caliber-6139b']
et=['Monochrome, histoire de l\'ETA 2824',MO+'the-history-of-the-eta-2824-the-mundane-calibre-that-shaped-the-industry/']
un=['Monochrome, Unitas 6497 et 6498',MO+'history-eta-unitas-6497-and-6498-hand-wound-lepine-savonette-movements-technical-guide']

# --- listes de pièces, telles que lues sur les fiches d'origine
S=str.split
b233=S('100 105 110 121 121/1 121/2 121/3 125 182 195 201 210 220 224 240 250 260 301 307 311 330 334 336 346 401 407 410 415 420 422 425 430 435 440 443 445 450 702 704 705 710 714 721 723 728 730 770 5.101 5.105 5.110 5.121 5.125 5.311 5.330 5.334 5.336 5.346 5.415 5.420 5.443 5.445 5.738 5.750')
q66=S('2.556 2.557/1 2.558 2.575 2.576 2.740 52.740')
q67=q66+S('145 2.561/1 2.577 52.561/1 52.577')
ps33=S('100 105 110 121 121/1 121/2 121/3 125 182 195 201 210 217 220 224 224/1 240 260 301 307 311 330 334 336 337 340 346 401 407 410 415 420 422 425 430 435 440 443 445 450 702 705 710 714 721 723 728 730 770 2.527 2.535 2.556 2.557/1 2.558 2.561/1 2.575 2.576 2.632 5.101 5.105 5.110 5.121 5.125 5.311 5.330 5.334 5.336 5.337 5.340 5.346 5.415 5.420 5.425 5.443 5.445 5.738 5.750 52.535 52.632')
ad=S('100 105 110 121/3 125 145 182 195 201 210 220 240 260 307 380 381 401 407 410 415 420 425 435 443 450 705 710 714 721 728 730 770 2.557/1 2.558 2.576 2.740 3.618 3.619 9.454 9.456')
b56=S('100 105 110 121/3 125 163/1 182 195 201/1 207 210 227 255 260 307 380 381 401 407 410 415 420 422 425 430 435 440 443 445 453 465 705 710 721 728 730 770 5.101 5.102 5.105 5.110 5.121 5.125 5.415 5.420 5.443 5.445 5.465 5.738 5.750 2.539 2.556 2.557/1 2.564 2.566 2.576 2.740 52.740 605 606 610 615 616 620 621')
a56=S('771 1.134 1.143/1 1.426 1.481 1.482 1.488 1.491 1.496 1.513 51.134 51.143 51.491 51.496 51.513')
j56=S('145 255/1 2.561/1 2.784')
crc=S('100 106 121/1 125 136 142 163/1 182 195 201/1 210 227 243 255 260 301 380 381 401 407 410 415 434 435/1 443 450 721 728 730 770 790 792 793 797 799 3.618 3.619 5.106 5.121 5.125 5.415 5.443 5.750 601 602 605 606 610 612 615 616 620 621')
crd=S('2.243 2.527 2.551 2.556 2.557 2.558 2.560 2.575 2.576 2.740 52.740')
r184=S('100 110 117 121/3 126/1 163 210 227 242 260 307 380 381 404 405 407 435 440 443 445 450 462 473 721 2.534 2.556 2.557/1 2.558 2.576 2.579 4.020 4.035 4.045 4.083 4.095 4.160 4.175 4.330 4.335 4.360 4.365 4.400 4.929 54.020 54.035 54.160 54.400 5.750')
re50=S('100 110 121 141 201 210 220 240 250 260 307 3.105 3.106 3.617 405 407 435 443 450 465 721 4.000 4.035 4.045 4.048 4.049 4.355 4.360 4.365 4.401 4.405 4.929 9.439 5.110 5.121 5.435 5.443 5.465 5.738 5.750 54.000 54.355 54.401 54.405 59.439 602 605 606 610 611 615')
q63=S('100 110 210 242 250 260 405 465 929 4.000 4.046 4.211 4.401 4.929 5.110 5.465 5.750 54.000 54.401')
f4611=S('100 105 110 121/3 125 182 1.143/1 201/1 210 227 255 260 307 380 381 401 415 425 705 710 721 730 770 5.101 5.105 5.110 5.121 5.125 5.750')

C=[]
def c(id,nom,fab,pays,an,typ,src,**k):
    y0,y1,txt,cert=an
    C.append(dict(id=id,nom=nom,fab=fab,pays=pays,y0=y0,y1=y1,an=txt,cert=cert,typ=typ,src=src,**k))
M,A,E,Q,DP='Remontage manuel','Automatique','Électromécanique','Quartz','Diapason'
FE='France Ébauches'
c('lip-43ac','43 AC','Lip','France',(1921,1939,'1921 à la Seconde Guerre mondiale','a'),M,[D('IM25005346')],lig='18',d=40.75,fn='Heures, minutes, petite seconde à 6 h (montre de gousset Lépine)',hist="Dessiné par Camille Jacot en 1920, produit à partir de 1921 à Besançon sous la direction d'André Donat. L'année de fin n'est pas donnée : le dossier indique seulement une production jusqu'à la guerre.")
c('vc-233','VC 233','Cupillard','France',(1931,None,'À partir de 1931','a'),M,[VC],lig='10 ½',d=23.7,h=4.5,f=18000,r='15',pr=36,fn='Heures, minutes, petite seconde',ech='Ancre',hist="Sorti en 1931 à Villers-le-Lac. Le dossier de l'Inventaire donne plus de 25 millions d'exemplaires à la création de France Ébauches en 1967. Une version de 11 ½ lignes (26 mm) existe aussi, et le VC 233D a la seconde au centre.")
c('parrenin-hp40','HP 40','Parrenin','France',(1948,None,'À partir de 1948','a'),M,[D('IM25005346')],lig='18',d=40.75,f=18000,r='15 à 17',pr=35,fn='Heures, minutes, petite seconde à 6 h',ech='Ancre',choc='Antichoc 102',hist="Mouvement de gousset créé à Villers-le-Lac. Lip l'a repris sous la référence R 167. La variante HP X 40 apparaît vers 1970.")
c('lip-r27','R 27','Lip','France',(1958,1962,'1958 à 1962','a'),E,[D('IM25005312')],hist="Premier mouvement électrique vendu par Lip, à partir de 1958, six ans après la présentation d'une première montre électrique. Remplacé par le R 148 en 1962.")
c('lip-r148','R 148','Lip','France',(1962,1967,'1962 à 1967','a'),E,[D('IM25005312'),F('Lip_R-148.pdf','Fiche technique Lip R 148')],lig='11 ½',d=26,h=5.8,f=18000,r='13 ou 14',fn='Heures, minutes, seconde au centre',ech="Impulsion magnétique par bobine, sans échappement à ancre",choc='Incabloc',hist="Conçu en deux ans environ par l'équipe de Jean Georges Laviolette. Vendu aux États-Unis fin 1962, puis en Europe l'année suivante. Remplacé par le R 184 à partir de 1967.",note="Les sources se contredisent sur les rubis : 13 gravés sur l'exemplaire du dossier, 14 sur la fiche technique. La liste des pièces existe sur la fiche, mais le texte du scan est décalé ; elle reste à saisir à la main.")
c('lip-r184','R 184 « Datolip »','Lip','France',(1964,None,'À partir de 1964','a'),E,[D('IM25005314'),D('IM25005312'),F('Lip_R-184.pdf','Fiche technique Lip R 184')],lig='11 ½',d=26,h=6.75,f=18000,r='14',fn='Heures, minutes, seconde au centre, date',ech="Impulsion magnétique par bobine, sans échappement à ancre",hist="Version à date du R 148, qu'il remplace à partir de 1967. Des montres ont encore été montées avec ce mouvement en 1985 à Charquemont.",note="Le texte lu sur la fiche donne 1 800 alternances par heure ; le dossier donne 18 000, valeur retenue.",p=r184)
c('lip-re50','RE 50','Lip','France',(1970,None,'À partir de 1970','a'),E,[D('IM25005313'),F('Lip_RE-50.pdf','Fiche technique Lip RE 50')],lig='7 ¾',d=17.6,h=6.75,f=21600,r='14',fn='Heures, minutes',ech="Impulsion par bobine commutée par transistor",choc='Incabloc',hist="Prototype montré en 1966, commercialisation en 1970 avec Ébauches SA, où il porte la référence ESA 9190.",note="Épaisseur de 6,75 mm sur la bride de pile, 5,45 mm sur le pont de balancier.",p=re50)
c('lip-r51','R 51','Lip','France',(1973,None,'À partir de 1973','a'),E,[D('IM25005313')],fn='Heures, minutes, date',hist='Dérivé du RE 50 avec date.')
c('lip-r53','R 53','Lip','France',(1975,None,'À partir de 1975','a'),E,[D('IM25005313')],fn='Heures, minutes, seconde au centre, date',hist='Dérivé du RE 50 avec date et seconde au centre.')
c('jeambrun-ps33c','PS 33 C','Jeambrun','France',(1960,1969,'Années 1960','b'),M,[D('IM25005364'),F('FE-Jeambrun_FE_PS-33-C.pdf','Fiche technique PS 33 C')],lig='11 ½',d=26,h=4.35,f=18000,r='15 à 21',pr=43,fn='Heures, minutes, jour, date',ech='Ancre',choc='Incabloc',hist="Famille PS 31, usinée à Maîche en partie sur des machines transfert conçues par Charles Collet. Après la fusion de 1967, le logo JEJ laisse place au logo FE.",p=ps33)
c('fe-233-60','FE 233-60 (VC 233-60)','Cupillard puis '+FE,'France',(1967,1973,'1967 à 1973','a'),M,[D('IM25005309'),VC,f233],lig='10 ½',d=23.7,h=4.25,f=18000,r='15 à 17',fn='Heures, minutes, petite seconde',ech='Ancre',choc='Epsilon 102',hist="Deuxième génération du VC 233, au mécanisme de mise à l'heure modifié, continuée par France Ébauches après la fusion.",p=b233)
c('fe-233-66','FE 233-66',FE,'France',(None,None,'','c'),M,[f233],lig='11 ½',d=26,h=5.0,f=18000,r='15 à 17',fn='Heures, minutes, petite seconde, date',ech='Ancre',hist='Version à date du 233-60.',p=b233+q66)
c('fe-233-67a','FE 233-67A',FE,'France',(None,None,'','c'),M,[f233],lig='11 ½',d=26,h=5.0,f=18000,r='15 à 17',fn='Heures, minutes, jour, date',ech='Ancre',hist='Version jour et date du 233-60, sans seconde.',p=b233+q67)
c('fe-233-69ad','FE 233-69 AD',FE,'France',(None,None,'','c'),M,[F('FE_233-69AD_233-69AD-21.pdf','Fiche technique France Ébauches 233/69 AD')],lig='11 ½',d=26,h=5.2,f=18000,r='17',fn='Heures et minutes sur disques (affichage digital), date',ech='Ancre',hist='Affichage par disques à guichets, sans aiguilles. La variante AD-21 bat à 21 600 alternances par heure.',p=ad)
c('fe-140','FE 140',FE,'France',(1967,None,'À partir de 1967 ou 1968','a'),M,[G140],lig='11 ½',d=26,h=4.03,f=21600,r='17',pr=48,fn='Heures, minutes, seconde au centre',ech='Ancre',choc='Epsilon 102',hist="Conçu par Charles Collet et mis au point par Fernand Zangiacomi, selon des témoignages oraux. Encore fabriqué à Maîche dans les années 1980. La famille compte au moins 12 modèles.")
c('fe-140-1','FE 140-1',FE,'France',(1970,None,'Début des années 1970','b'),M,[D('IM25005307'),G140],lig='11 ½',d=26,h=4.54,f=21600,r='17 à 21',pr=48,fn='Heures, minutes, seconde au centre, date',ech='Ancre',choc='Epsilon 102',hist="FE 140 avec date. L'exemplaire du dossier est daté de 1975 environ.")
c('fe-140-2a','FE 140-2A',FE,'France',(1970,None,'Début des années 1970','b'),M,[D('IM25005307'),G140],lig='11 ½',d=26,h=4.88,f=21600,r='17',pr=48,fn='Heures, minutes, seconde au centre, jour, date',ech='Ancre',choc='Epsilon 102',hist="FE 140 avec jour et date, jours abrégés en français sur trois lettres.")
c('fe-140-c','FE 140-C',FE,'France',(1975,2009,'Dernier quart du XXe siècle ou début du XXIe','b'),M,[D('IM25005353')],lig='11 ½',d=26,h=4.05,f=21600,r='17',pr=45,fn='Heures, minutes, seconde au centre',ech='Ancre',choc='Epsilon 108',hist="Évolution du FE 140, ponts décorés de côtes de Genève sur l'exemplaire étudié.")
pp3=[x for x in b56 if x not in S('207 453 465 5.102 5.465 2.539 2.564 2.566')]
n36="Remplacé par la série 4600, commercialisée à partir de fin 1975. L'année de sortie n'est pas donnée par les sources lues."
for i,(fnn,h) in {'3600':('',3.6),'3601':(', date',3.6),'3602':(', jour, date',4.45)}.items():
    c('fe-'+i,'FE '+i,FE,'France',(None,1975,"Jusque vers 1975 (début à trouver)" if i!='3600' else '','b' if i!='3600' else 'c'),M,[f36]+([f46] if i!='3600' else []),lig='11 ½',d=26,h=h,f=21600,r='17',fn='Heures, minutes, seconde au centre'+fnn,ech='Ancre',hist=n36 if i!='3600' else 'Version de base de la famille 3600, sans date.',note='La liste des pièces figure sur la fiche, mais une partie des numéros est décalée dans le texte du scan ; elle reste à saisir à la main.')
C[-3]['y1']=None
for i,(fnn,h) in {'3610':('',5.25),'3611':(', date',5.25),'3612':(', jour, date',6.1)}.items():
    c('fe-'+i,'FE '+i,FE,'France',(None,1975 if i!='3610' else None,"Jusque vers 1975 (début à trouver)" if i!='3610' else '','b' if i!='3610' else 'c'),A,[f361]+([D('IM25005308')] if i!='3610' else []),lig='11 ½',d=26,h=h,f=21600,r='17, 21 ou 25',fn='Heures, minutes, seconde au centre'+fnn,hist=n36 if i!='3610' else 'Version automatique de base de la famille 3600, sans date.',note='La liste des pièces figure sur la fiche, mais le texte du scan est incomplet ; elle reste à saisir à la main.')
for i,(t,fnn,h) in {'4601':(M,', date',3.91),'4602':(M,', jour, date',4.55),'4611':(A,', date',5.51)}.items():
    c('fe-'+i,'FE '+i,FE,'France',(1975,1977,'Fin 1975 à 1977','b'),t,[f46,D('IM25005308')],lig='11 ½',d=26,h=h,f=21600,r='17',fn='Heures, minutes, seconde au centre'+fnn,ech='Ancre',hist=f"Remplace le FE {'36'+i[2:]}. Correction rapide du calendrier par une troisième position de la tige. Les dates sont celles établies pour le 4612 de la même famille.")
c('fe-4612','FE 4612',FE,'France',(1975,1977,'1975 à 1977','a'),A,[D('IM25005308'),f46],lig='11 ½',d=26,h=6.15,f=21600,r='17',pr='44 à 47',fn='Heures, minutes, seconde au centre, jour, date',ech='Ancre',choc='Incabloc',hist='Commercialisé fin 1975 en remplacement du FE 3612.',note="Épaisseur de 6,15 mm dans le bulletin de février 1977, de 5,9 à 6 mm dans le dossier de l'Inventaire.")
for i,fnn,h in (('4611-A',', date',5.51),('4612-A',', jour, date',6.15)):
    c('fe-'+i.lower(),'FE '+i,FE,'France',(1977,None,'À partir de septembre-octobre 1977','a'),A,[D('IM25005308'),f46a],lig='11 ½',d=26,h=h,f=21600,r='17',fn='Heures, minutes, seconde au centre'+fnn,hist=f'Évolution du FE {i[:4]}.',note='Liste de pièces partielle : seules les pièces lues sans ambiguïté sont reprises.',p=f4611)
for i,t,fnn,h,x in (('5601',M,', date',3.8,[]),('5602',M,', jour, date',4.25,j56),('5606',M,', mois, date',4.25,S('2.562/1')),('5611',A,', date',5.05,a56),('5612',A,', jour, date',5.5,a56+j56),('5616',A,', mois, date',5.5,a56+S('2.562/1'))):
    k={}
    if i=='5601': k=dict(pr=47,note="La base Ranfft, citée par le dossier, donne 18 000 alternances par heure ; la fiche du fabricant donne 21 600, valeur retenue.")
    if i=='5611': k=dict(pr='44 à 47')
    c('fe-'+i,'FE '+i,FE,'France',(1975,2009,'Dernier quart du XXe siècle ou début du XXIe','b'),t,[f56]+([D('IM25005354')]),lig='11 ½',d=26,h=h,f=21600,r='17',fn='Heures, minutes, seconde au centre'+fnn,ech='Ancre',hist="Famille déclinée en versions manuelles (5601, 5602, 5606) et automatiques (5611, 5612, 5616). Angle de levée de 52°.",p=b56+x,**k)
c('parrenin-hp740','HP 740','Parrenin (groupe Remex)','France',(1977,1990,'1977 à 1990','a'),M,[D('IM25005365')],lig='11',d=24.8,h=4.8,f=18000,r='1',ech='Ancre à goupilles (type Roskopf)',choc='Novochoc ou Novodiac (incertain)',hist="Mouvement économique fabriqué à Villers-le-Lac après la reprise de Parrenin par Remex, de Hong Kong, qui arrête le mécanique en 1990.")
for i,fnn,h,x in (('860','',4.45,[]),('862',', date',5.4,crd),('863',', jour, date',5.6,crd+S('2.561/1 2.573 2.577'))):
    c('crc-'+i,'CRC '+i,'Montres Esperanto','France',(None,None,'','c'),M,[fcrc],lig='10 ½',d=23.7,h=h,f=18000,fn='Heures, minutes, seconde au centre'+fnn,ech='Ancre à goupilles (type Roskopf)',hist='Fabriqué à Morteau (Doubs).',p=crc+x)
c('cattin-c66','C 66 Calendrier','Cattin (Mortima)','France',(None,None,'','c'),M,[F('Cattin_C_66-calendrier.pdf','Fiche technique Cattin C 66')],lig='10 ½ ou 11 ½',d=23.7,h=3.95,f=18000,r='15',fn='Heures, minutes, seconde au centre, date',ech='Ancre à goupilles (type Roskopf)',hist='Fabriqué à Morteau (Doubs). Existe aussi en 26 mm.',note='Le scan est difficile à lire : épaisseur et diamètres à vérifier sur la fiche. Une soixantaine de pièces restent à saisir.')
c('lorsa-p62','P 62','Lorsa','France',(1960,1969,'Années 1960','b'),M,[['Caliber Corner, Lorsa P62','https://calibercorner.com/lorsa-caliber-p62']],lig='10 ½',d=23.7,h=4.38,f=18000,r='17 ou 21',fn='Heures, minutes, seconde au centre',choc='Variable, parfois Kif',hist="Fabriqué à Annemasse par L'Horlogerie de Savoie. Monté sous de nombreuses marques, dont Rodex, Clyda, Vog et Dilecta.",note='Une seule source, non officielle. À confirmer aux archives départementales de Haute-Savoie.')
c('fe-5120','FE 5120',FE,'France',(1980,1985,'Vers 1980 à 1985','b'),Q,[D('IM25005310'),F('FE_5120_5130-A.pdf','Fiche technique France Ébauches 5120, 5130')],dim='13 × 15,15 mm',h=2.55,r='1',fn='Heures, minutes',hist='Succède au FE 5020. Pièces métalliques faites à Maîche, assemblage à Valdahon.',p=S('100 110 465 4.000 4.929 4.211 210 260 250 242 407 405 435 443 4.046 4.401'),note="Sur la fiche technique, l'encombrement total est de 13 × 15,55 mm. Liste de pièces partielle.")
c('fe-6120','FE 6120',FE,'France',(1980,1985,'Vers 1980 à 1985','b'),Q,[D('IM25005310')],lig='6 ¾ × 8',dim='15,3 × 18,2 mm',h=2.5,hz=32768,r='1',fn='Heures, minutes',hist='Le FE 6130 est sa version à seconde au centre. Moteur à 3 impulsions par minute.')
c('fe-6320','FE 6320',FE,'France',(1980,1999,'Années 1980 et 1990','b'),Q,[D('IM25005367'),F('FE_6320-A.pdf','Fiche technique France Ébauches 6320 A')],lig='6 ¾ × 8',dim='15,3 × 18,2 mm',h=3.6,hz=32768,r='0 à 2',fn='Heures, minutes',hist='Fiche technique de la version A datée de 1980.',note="Rubis contradictoires : 2 sur la fiche de la version A, aucun selon la documentation citée par le dossier.",p=q63)
c('fe-6920','FE 6920',FE,'France',(1980,1999,'Années 1980 et 1990','b'),Q,[D('IM25005367')],lig='6 ¾ × 8',dim='15,3 × 18,2 mm',h=2.6,hz=32768,r='0',fn='Heures, minutes',hist='Version économique du 6320. Fiche technique datée de 1989.')
c('fe-7221','FE 7221',FE,'France',(1980,1989,'Années 1980','b'),Q,[D('IM25005368'),f70],lig='11 ½',d=26,h=3.0,hz=32768,r='1',fn='Heures, minutes, seconde au centre, date',hist="Famille d'au moins 10 modèles en trois tailles (8 ¾, 10 ½ et 11 ½ lignes).",p=S('100 110 145 210 227 242 255 260 405 407 435 443 445 450 2.556 2.557/1 2.566 2.576 2.740 4.000 4.046 4.211 4.401 4.929'),note='Liste de pièces partielle, convertie depuis la numérotation à cinq chiffres de la fiche.')
c('fe-11500','FE 11500',FE,'France',(1980,1999,'Années 1980 et 1990','b'),Q,[D('IM25005311')],lig='11 ½',d=26.25,h=3.35,r='7',fn='Heures, minutes, date, jour, mois, phase de lune',hist='Trois petits compteurs à 3, 9 et 12 h et un disque de lune à 6 h.')
c('valjoux-72','72','Valjoux','Suisse',(1938,1974,'1938 à 1974','a'),M,[['Worn & Wound, Valjoux 72',WW+'chronography-9-valjoux-72-the-drivers-engine/'],['Revolution, Valjoux 72','https://revolutionwatch.com/valjoux-72-a-chronograph-in-a-million/']],lig='13',f=18000,fn='Heures, minutes, petite seconde, chronographe 30 minutes et 12 heures',hist='Chronographe à roue à colonnes. Près de 750 000 exemplaires toutes variantes confondues selon Revolution, qui précise que le nombre exact est incalculable. Dérivés : 72C, 88, 720, 721, 724, 730 et les Rolex 722 et 727.')
c('unitas-6497','6497 et 6498','Unitas puis ETA','Suisse',(1950,None,'À partir des années 1950','b'),M,[un],lig='16 ½',d=36.6,h=4.5,f=18000,r='15 ou 17',pr=46,fn='Heures, minutes, petite seconde',hist="Le 6497 est de type Lépine, le 6498 de type savonnette. Renommés ETA 6497-1 et 6498-1 en 1967 ; les versions -2 battent à 21 600. Réserve de marche donnée pour les versions -1.")
c('hamilton-500','500','Hamilton','États-Unis',(1957,1959,'1957 à 1959','a'),E,[rond],hist='Sorti le 3 janvier 1957. Deux fils de contact très fins touchent le balancier et demandent un réglage délicat.')
c('hamilton-500a','500A','Hamilton','États-Unis',(1959,None,'À partir de 1959','a'),E,[rond],hist='Presque identique au 500 : bride de pile simplifiée et antichocs modifiés.')
c('hamilton-505','505','Hamilton','États-Unis',(1961,None,'À partir de 1961','a'),E,[rond],hist="Remplace les fils de contact par un contact non réglable porté par le balancier.")
c('accutron-214','Accutron 214','Bulova','États-Unis',(1960,None,'À partir de 1960','a'),DP,[acc,['Electric Watches, Accutron 214','https://electric-watches.co.uk/makers/accutron/accutron-214/']],d=28.7,h=5.5,hz=360,hist='Mouvement à diapason, roue d\'index de 300 dents. À partir de 1968, la numérotation passe à 2140 et suivants.')
c('accutron-218','Accutron 218','Bulova','États-Unis',(1965,None,'À partir de 1965','a'),DP,[acc],d=29.7,h=4.9,hz=360,hist="Plus mince que le 214, roue d'index de 320 dents.")
c('zenith-3019','El Primero 3019 PHC','Zenith','Suisse',(1969,1975,'1969 à 1975','a'),A,[['Zenith, dossier de presse des 50 ans','https://pressroom.zenith-watches.com/app/uploads/2019/01/ZENITH_ENG_El-Primero-50th-Anniversary.pdf'],['Monochrome, El Primero',MO+'the-zenith-el-primero-revisiting-one-of-the-most-iconic-movements-ever/']],h=6.5,f=36000,pr=50,fn='Chronographe, date',hist="Présenté le 10 janvier 1969 au Locle, vendu à partir d'octobre 1969. Arrêté en 1975 ; Charles Vermot cache l'outillage. La production reprend ensuite, avec des livraisons à Rolex à partir de 1988.")
c('calibre-11','Calibre 11','Heuer, Breitling, Hamilton-Büren, Dépraz','Suisse',(1969,1971,'1969 à 1971','b'),A,[c11],d=31,h=7.7,f=19800,r='17',pr=42,fn='Heures, minutes, date, chronographe 30 minutes et 12 heures',hist='Base Büren à micro-rotor et module de chronographe Dépraz, couronne à 9 h. Le Calibre 12 prend sa suite en 1971.')
c('calibre-12','Calibre 12','Heuer, Breitling, Hamilton-Büren, Dépraz','Suisse',(1971,None,'À partir de 1971','a'),A,[c11],f=21600,fn='Heures, minutes, date, chronographe 30 minutes et 12 heures',hist='Évolution du Calibre 11, ressort de barillet plus fort et cadence relevée.')
c('seiko-6139a','6139A','Seiko','Japon',(1969,1971,'1969 à 1971','b'),A,[cc6,sk],d=27,h=7.2,f=21600,r='17',fn='Chronographe 30 minutes, date',hist='Chronographe automatique à roue à colonnes et embrayage vertical, sans remontage manuel.',note="L'épaisseur vient d'un article sur le 6139 en général.")
c('seiko-6139b','6139B','Seiko','Japon',(1971,1978,'Vers 1971 à 1978','b'),A,[cc6,sk],d=27,h=7.1,f=21600,r='17',fn='Chronographe 30 minutes, jour, date',choc='Diashock',hist='Suite du 6139A.',note='Fin de production vers 1977 selon Worn & Wound, vers 1978 selon Caliber Corner.')
c('seiko-6138','6138','Seiko','Japon',(1970,None,'À partir de 1970','a'),A,[sk],d=27,h=7.9,f=21600,r='21 ou 23',fn='Chronographe 30 minutes et 12 heures',hist='Famille du 6139 avec compteur des heures.')
c('citizen-8110','8110','Citizen','Japon',(1977,1980,'1977 à 1980','b'),A,[sk],d=27,h=6.9,f=28800,r='23',fn='Chronographe flyback 30 minutes et 12 heures',hist='Roue à colonnes, embrayage vertical et remontage manuel possible.')
c('seiko-35sq','Quartz Astron 35SQ','Seiko','Japon',(1969,None,'À partir du 25 décembre 1969','a'),Q,[['Epson, Seiko Quartz Astron 35SQ','https://corporate-origin.epson.biz/en/about/history/milestone-products/1969-12-35sq.html'],['Wikipédia (en), Astron','https://en.wikipedia.org/wiki/Astron_(wristwatch)']],d=30,h=5.3,hz=8192,r='8',hist='Montre à quartz annoncée à Tokyo au prix de 450 000 yens en boîtier or. Précision de ±5 secondes par mois, pile d\'un an ou plus.',note='6,10 mm d\'épaisseur avec le logement de pile.')
c('beta-21','Beta 21','Centre électronique horloger','Suisse',(1970,1971,'1970 à 1971','a'),Q,[['Wikipédia (en), Omega Electroquartz','https://en.wikipedia.org/wiki/Omega_Electroquartz'],['Watch-Wiki, Beta 21','https://www.watch-wiki.net/doku.php?id=Beta_21']],hz=8192,hist='Mouvement à quartz commun à une vingtaine de marques suisses, dévoilé le 10 avril 1970. Environ 6 000 exemplaires. Le signal est divisé à 256 Hz pour entraîner un moteur vibrant.')
c('eta-2824','2824','ETA','Suisse',(1971,None,'À partir de 1971','a'),A,[et],d=25.6,h=4.6,r='17, 21 ou 25',hist="Conception généralement rattachée à l'Eterna 1427.",note="Cotes données par l'article pour la famille 2824.")
c('eta-2824-1','2824-1','ETA','Suisse',(1979,1982,'1979 à 1982','a'),A,[et],d=25.6,h=4.6,hist='Version intermédiaire avant le 2824-2.',note="Cotes données par l'article pour la famille 2824.")
c('eta-2824-2','2824-2','ETA','Suisse',(1982,None,'À partir de 1982','a'),A,[et],lig='11 ½',d=25.6,h=4.6,f=28800,r='25',pr=38,fn='Heures, minutes, seconde au centre, date',hist='Version la plus répandue de la famille.')

EV=[[1931,'Cupillard sort le VC 233 à Villers-le-Lac',VC[1]],[1933,"Brevet de l'antichoc Incabloc",D('IM25005308')[1]],
[1952,'Lip présente sa montre électrique',D('IM25005312')[1]],[1957,'Hamilton vend une montre électrique à pile, le 3 janvier',rond[1]],[1960,'Bulova lance l\'Accutron à diapason',acc[1]],
[1967,'Cupillard, Jeambrun, Technic Ébauche et Femga (Annemasse) fusionnent en France Ébauches, le 3 avril',D('IM25005368')[1]],
[1968,"France Ébauches ferme le site Femga d'Annemasse",D('IM25005354')[1]],
[1969,"Zenith présente l'El Primero le 10 janvier, Seiko l'Astron à quartz le 25 décembre",None],[1970,'Les marques suisses dévoilent le Beta 21, le 10 avril','https://www.watch-wiki.net/doku.php?id=Beta_21'],
[1975,'Zenith arrête ses mouvements mécaniques ; France Ébauches ouvre Valdahon',None],[1981,'Fermeture du site Cupillard de Villers-le-Lac',VC[1]],
[1988,'Zenith livre ses premiers El Primero à Rolex',None],[1995,'France Ébauches quitte Maîche et se replie à Valdahon',D('IM25005308')[1]],[2009,'Fin de Technotime Microtechnique, ex-France Ébauches',D('IM25005308')[1]]]
import lot2, montres, lot4, cotes
lot2.ajoute(c,C,D,F,VC,ps33,b56,j56);EV+=lot4.EV4;EV.sort(key=lambda e:e[0]);TODO=lot2.TODO2
montres.ajoute(c,C,D,F);lot4.ajoute(c,C,D,F);cotes.ajoute(C)

# --- nomenclature commune : numéro | nom | rôle
N='''Bâti
100|Platine|Plaque de base sur laquelle toutes les autres pièces sont montées.
105|Pont de barillet|Tient le haut du barillet et du rochet.
106|Pont de barillet et de rouage|Un seul pont pour le barillet et les roues.
110|Pont de rouage|Tient les pivots supérieurs des roues.
117|Pont d'échappement|Tient la roue d'échappement ou la roue qui en tient lieu.
121|Pont de balancier (coq)|Tient le haut du balancier et porte la raquette.
121/1|Pont de balancier pour antichoc|Coq percé pour recevoir un amortisseur.
121/2|Pont de balancier pour porte-piton mobile|Coq dont le porte-piton se déplace pour régler le repère.
121/3|Pont de balancier pour porte-piton mobile et antichoc|Coq qui réunit les deux dispositifs.
125|Pont d'ancre|Tient le haut de la tige d'ancre.
126/1|Pont de roue de moyenne|Petit pont propre à la roue de moyenne.
136|Bride de tige de remontoir|Retient la tige dans le mouvement.
141|Cale de pont de balancier|Règle la hauteur du coq.
142|Support de pont de balancier|Embase sous le coq.
145|Support de cadran|Met le cadran à la bonne hauteur au-dessus du calendrier.
163|Tube de centre|Guide l'axe de la seconde au centre.
163/1|Tube de centre|Guide l'axe de la seconde au centre.
Énergie
182|Barillet avec couvercle|Boîte dentée qui contient le ressort et entraîne le rouage.
195|Arbre de barillet|Axe sur lequel s'enroule le ressort.
770|Ressort de barillet|Lame enroulée qui stocke l'énergie du remontage.
771|Ressort à bride glissante|Ressort d'automatique : il glisse en fin d'armage au lieu de casser.
Rouage
201|Roue de centre|Fait un tour par heure et porte la chaussée.
201/1|Grande moyenne|Première roue après le barillet quand la seconde passe au centre.
207|Pignon des minutes|Entraîne l'aiguille des minutes quand il n'y a pas de roue de centre.
210|Roue de moyenne|Relie la roue de centre à la roue de seconde.
217|Roue de moyenne pour contre-pivot|Variante avec contre-pivot supérieur.
220|Roue de seconde, pivot court|Fait un tour par minute, sans aiguille.
224|Roue de seconde, pivot long|Le pivot prolongé porte l'aiguille de petite seconde.
224/1|Roue de seconde, pivot long, pour contre-pivot|Variante avec contre-pivot supérieur.
227|Roue de seconde au centre|Porte l'aiguille de seconde au milieu du cadran.
Minuterie
240|Chaussée lanternée|Tube serré à friction sur l'axe de centre ; porte l'aiguille des minutes.
242|Chaussée avec roue entraîneuse|Chaussée menée par le rouage, avec friction pour la mise à l'heure.
243|Chaussée sans lanternage|Chaussée sans pincement.
250|Roue des heures|Fait un tour en 12 heures et porte l'aiguille des heures.
255|Roue des heures pour seconde au centre|Roue des heures percée pour laisser passer la seconde.
255/1|Clavette d'indicateur de jour|Retient le disque des jours.
260|Roue de minuterie|Démultiplie la chaussée vers la roue des heures.
462|Pont de minuterie|Tient la roue de minuterie et le renvoi.
465|Couvre-rouage de minuterie|Plaque qui maintient la minuterie en place.
Échappement et réglage
702|Roue d'échappement pour deux contre-pivots|Libère l'énergie dent par dent.
704|Roue d'échappement pour contre-pivot supérieur|Libère l'énergie dent par dent.
705|Roue d'échappement, pivots droits|Libère l'énergie dent par dent.
710|Ancre montée|Bloque et libère la roue d'échappement, pousse le balancier.
714|Tige d'ancre|Axe de l'ancre.
721|Balancier avec spiral plat|Organe réglant : ses oscillations donnent la cadence.
723|Axe de balancier|Porte le balancier entre ses deux pivots.
728|Axe de balancier pour antichoc|Axe aux pivots adaptés à un amortisseur.
730|Plateau|Disque sur l'axe ; sa cheville reçoit l'impulsion de l'ancre.
301|Raquette pour spiral plat|Change la longueur active du spiral : avance ou retard.
307|Raquette avec porte-piton mobile|Règle séparément la marche et le repère.
311|Coqueret supérieur de balancier|Plaque et contre-pivot au-dessus du balancier.
330|Coqueret inférieur de balancier|Plaque et contre-pivot sous le balancier.
334|Plaque de contre-pivots pour deux roues|Contre-pivots communs à deux mobiles.
336|Contre-pivot supérieur de roue d'échappement|Limite le jeu et garde l'huile.
337|Contre-pivot supérieur de roue de moyenne|Limite le jeu et garde l'huile.
340|Contre-pivot supérieur de roue de seconde|Limite le jeu et garde l'huile.
346|Contre-pivot inférieur de roue d'échappement|Limite le jeu et garde l'huile.
380|Antichoc supérieur|Amortit les chocs sur le pivot du balancier.
381|Antichoc inférieur|Amortit les chocs sur le pivot du balancier.
3.105|Antichoc supérieur|Amortit les chocs sur le pivot du balancier.
3.106|Antichoc inférieur|Amortit les chocs sur le pivot du balancier.
3.617|Chaton combiné de roue d'encliquetage|Monture de pierre sous la roue d'encliquetage.
3.618|Chaton combiné supérieur de balancier|Pierre et contre-pivot réunis dans une monture.
3.619|Chaton combiné inférieur de balancier|Pierre et contre-pivot réunis dans une monture.
790|Roue d'échappement à goupilles pivotée|Roue pour échappement Roskopf.
792|Axe de balancier à plateau|Axe pour échappement Roskopf.
793|Balancier avec plateau et spiral|Ensemble réglant pour échappement Roskopf.
797|Ancre à goupilles|Ancre à chevilles d'acier à la place des palettes en rubis.
799|Plateau pour ancre à goupilles|Reçoit l'impulsion de l'ancre.
Remontoir et mise à l'heure
401|Tige de remontoir|Axe de la couronne.
404|Tige pour boîte étanche|Tige en version pour boîtier étanche.
405|Tige de mise à l'heure|Tige sans fonction de remontage, pour mouvement à pile.
407|Pignon coulant|Glisse sur la tige : remontage d'un côté, mise à l'heure de l'autre.
410|Pignon de remontoir|Transmet la rotation de la tige à la roue de couronne.
415|Rochet|Roue fixée sur l'arbre de barillet, qui arme le ressort.
420|Roue de couronne|Relie le pignon de remontoir au rochet.
422|Noyau de roue de couronne|Centre la roue de couronne.
425|Cliquet|Empêche le rochet de revenir en arrière.
430|Ressort de cliquet|Plaque le cliquet contre le rochet.
434|Cliquet-ressort|Cliquet et ressort en une seule pièce.
435|Bascule|Déplace le pignon coulant.
435/1|Bascule-ressort|Bascule qui fait aussi ressort.
440|Ressort de bascule|Ramène le pignon coulant en position de remontage.
443|Tirette|Suit la tige quand on tire la couronne et actionne la bascule.
445|Sautoir de tirette|Donne les crans des positions de la couronne.
450|Renvoi|Roue entre le pignon coulant et la minuterie.
453|Renvoi intermédiaire|Roue supplémentaire de mise à l'heure.
473|Levier d'arrêt|Arrête le mouvement pendant la mise à l'heure.
Calendrier
2.243|Chaussée du calendrier|Chaussée propre aux versions à date.
2.527|Entretoise de quantième|Cale sous le mécanisme de date.
2.534|Siège d'indicateur de quantième|Guide le disque de date.
2.535|Plaque de maintien de quantième|Garde le disque de date en place.
2.539|Commande de correcteur|Actionne la correction rapide de la date.
2.551|Plaque de calendrier|Porte le mécanisme de date.
2.556|Roue entraîneuse de quantième|Fait un tour en 24 heures et pousse la date.
2.557|Indicateur de quantième|Disque marqué de 1 à 31.
2.557/1|Indicateur de quantième décalqué|Disque marqué de 1 à 31.
2.558|Roue des heures à double denture|Mène aussi le calendrier.
2.560|Roue entraîneuse de l'étoile des jours|Fait avancer le jour.
2.561/1|Étoile des jours avec disque|Porte les noms des jours.
2.562/1|Indicateur de mois|Porte les noms des mois.
2.564|Couvre-correcteur|Maintient le correcteur.
2.566|Correcteur de quantième|Avance la date par la couronne.
2.573|Ressort de sautoir des jours|Appuie sur le sautoir.
2.575|Ressort de sautoir de quantième|Appuie sur le sautoir.
2.576|Sautoir de quantième|Cale le disque de date sur chaque jour.
2.577|Sautoir des jours|Cale l'étoile des jours.
2.579|Semelle de sautoir|Support du sautoir de date.
2.632|Bascule de déclenchement de quantième|Fait sauter la date d'un coup.
2.740|Plaque de maintien du calendrier|Couvre et tient le mécanisme.
2.784|Sautoir double|Cale ensemble le jour et la date.
9.454|Indicateur des heures|Disque des heures pour affichage digital.
9.456|Indicateur des minutes|Disque des minutes pour affichage digital.
Remontage automatique
1.134|Bâti du dispositif automatique|Porte le mécanisme de remontage par la masse.
1.143/1|Masse oscillante|Tourne avec les gestes du poignet et arme le ressort.
1.426|Ressort-cliquet d'automatique|Retient le rouage automatique.
1.481|Mobile de réduction|Réduit la vitesse de la masse.
1.482|Mobile entraîneur de rochet|Transmet l'armage au rochet.
1.488|Roue à cliquet|Garde un seul sens de rotation utile.
1.491|Verrou de masse|Fixe la masse oscillante.
1.496|Axe de masse|Axe de la masse oscillante.
1.513|Plaque de maintien des roues à cliquet|Tient le rouage automatique.
Électricité et quartz
929|Capuchon de protection|Protège le mouvement avant emboîtage.
4.000|Module électronique|Circuit qui pilote le moteur ou la bobine.
4.020|Stator avec bobine|Crée l'impulsion magnétique.
4.035|Bride d'alimentation|Amène le courant de la pile.
4.045|Isolateur de bride d'alimentation|Évite le court-circuit avec la platine.
4.046|Isolateur de pile|Évite le court-circuit avec la platine.
4.048|Canon de bride d'alimentation|Guide isolé de la bride.
4.049|Fixation de bride d'alimentation|Tient la bride.
4.083|Repos de contact|Position de repos du contact.
4.095|Shunt magnétique|Détourne une partie du flux magnétique.
4.160|Connexion|Conducteur entre bobine et contact.
4.175|Diode|Supprime l'étincelle à la coupure du contact.
4.211|Rotor|Aimant tournant du moteur pas à pas.
4.330|Levier d'encliquetage monté|Transforme l'oscillation du balancier en avance du rouage.
4.335|Aimant de levier d'encliquetage|Rappelle le levier en position.
4.355|Régulateur d'amplitude|Limite l'amplitude du balancier.
4.360|Roue d'encliquetage pivotée|Avance d'une dent à chaque oscillation.
4.365|Aimant de roue d'encliquetage|Cale la roue entre deux avances.
4.400|Pont de pile|Maintient la pile.
4.401|Bride de maintien de pile|Maintient la pile.
4.405|Bride de contact|Assure le contact électrique.
4.929|Pile|Source d'énergie.
9.439|Levier d'arrêt de balancier|Bloque le balancier à la mise à l'heure.
Pierres
601|Pierre de centre, dessus|Palier du pivot supérieur.
602|Pierre de centre, dessous|Palier du pivot inférieur.
605|Pierre de moyenne, dessus|Palier du pivot supérieur.
606|Pierre de moyenne, dessous|Palier du pivot inférieur.
610|Pierre de seconde, dessus|Palier du pivot supérieur.
611|Pierre de seconde, dessous|Palier du pivot inférieur.
612|Pierre de seconde au centre, dessus|Palier du pivot supérieur.
615|Pierre d'échappement, dessus|Palier du pivot supérieur.
616|Pierre d'échappement, dessous|Palier du pivot inférieur.
620|Pierre d'ancre, dessus|Palier du pivot supérieur.
621|Pierre d'ancre, dessous|Palier du pivot inférieur.'''
noms={};g=''
for l in (N+'\n'+lot2.NOMS2).split('\n'):
    if '|' not in l: g=l;continue
    n,a,b=l.split('|');noms[n]=dict(n=n,nom=a,role=b,g=g)
SP={'5.101':'Vis de fixage','5.102':'Vis de fixage spéciale','5.738':'Vis de piton','5.750':'Vis de cadran','52.543':'Vis'}
def vis(n):
    if n in SP: return dict(n=n,nom=SP[n],role={'5.738':'Fixe le piton du spiral.','5.750':'Serre un pied de cadran.'}.get(n,'Fixe le mouvement dans la boîte.'),g='Vis')
    m=re.match(r'5(\d?)\.(.+)$',n)
    if not m: return None
    base=(m[1]+'.' if m[1] else '')+m[2]
    t=next((noms[k] for k in (base,base+'/1',base+'/3',base.split('/')[0]) if k in noms),None)
    return t and dict(n=n,nom='Vis : '+t['nom'][0].lower()+t['nom'][1:],role=f"Fixe la pièce {t['n']}.",g='Vis',de=t['n'])
use={}
for x in C:
    x['p']=list(dict.fromkeys(x.get('p',[])))
    for n in x['p']:
        if n not in noms:
            v=vis(n); assert v,(x['id'],n); noms[n]=v
        use[n]=use.get(n,0)+1
assert len({x['id'] for x in C})==len(C)
pieces=[p for p in noms.values() if p['n'] in use]
o=[l for l in N.split('\n') if '|' not in l]+['Vis']
num=lambda n:[float(x) for x in re.findall(r'\d+',n)]
pieces.sort(key=lambda p:(o.index(p['g']),'.' in p['n'],num(p['n'])))
here=os.path.dirname(os.path.abspath(__file__))
def w(f,rows): open(os.path.join(here,'../site',f),'w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps({k:v for k,v in r.items() if v not in (None,'',[])},ensure_ascii=False) for r in rows)+'\n]\n')
w('calibres.json',C);w('pieces.json',pieces)
w('reperes.json',[dict(y=a,t=b,u=u) for a,b,u in EV]+[dict(todo=t) for t in TODO])
print(len(C),'calibres',len(pieces),'pièces',sum(bool(x['p']) for x in C),'avec pièces',len({x['fab'] for x in C}),'fabricants',{k:sum(x['cert']==k for x in C) for k in 'abc'}, 'montres',sum(len(x.get('m',[])) for x in C),'dans',sum('m' in x for x in C),'cotes',sum(len(x.get('q',{})) for x in C),'liens pièce-calibre',sum(use.values()))
print([k for k in noms if k not in use and k in noms])
