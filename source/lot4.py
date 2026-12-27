"""Lot 4 : fabricants français depuis 1945 (27/12/2026). Appelé par donnees.py, après montres.py.
Source principale : dossiers d'usines de l'Inventaire du patrimoine, lus sur la plateforme nationale POP."""
POP=lambda n,t:[f'Inventaire du patrimoine, dossier {n} ({t})','https://pop.culture.gouv.fr/notice/merimee/'+n]
PAR=POP('IA25001442','usine Parrenin');REM=POP('IA25001445','usine Parrenin, 1990');CRC=POP('IA25001791','usine Cupillard-Vuez-Rième')
CAT=POP('IA25001849','manufacture Cattin');ISA=POP('IA25001448','usine Isa France');ANG=POP('IA25001451','manufacture Marius Anguenot');TEC=POP('IA25001364','Technic Ébauche')
FEB=["Inventaire du patrimoine, dossier IA25001958 (France Ébauches), copie en ligne",'https://fr.readkong.com/page/usines-et-mouvements-de-la-societe-france-ebauches-5542324']
SEF=['MaCommune, 9 janvier 2012','https://www.macommune.info/57-salaries-de-haute-savoie-obliges-de-s-installer-a-villers-le-lac-65300/']
def ajoute(c,C,D,F):
    M,Q='Remontage manuel','Quartz';V='Villers-le-Lac, Doubs';MO='Morteau, Doubs'
    G='Ancre à goupilles (type Roskopf)';B={x['id']:x for x in C}
    an=lambda y:(y,None,f'À partir de {y}','a')
    # Parrenin
    def H(id,nom,y,**k): c('parrenin-'+id,nom,'Parrenin','France',an(y),M,[PAR],lieu=V,**k)
    H('hp25','HP 25',1940,lig='5 ¼',d=11.54)
    H('hp60','HP 60',1959,lig='11 ½',d=25.93,hist="Modernisé en 1972. Fabriqué par frappe à chaud dans les années 1960-1965. Un exemplaire de série réglé par Gérard Boillon obtient la médaille d'or au concours chronométrique de Besançon en janvier 1968.")
    H('hp45','HP 45',1960,lig='10 ½',ech=G,hist="Réservé aux Ets Cupillard-Vuez-Rième, de Morteau.",note="Correspond sans doute au CVR 45, dessiné par le Cetehor et confié à Parrenin : les deux dossiers se recoupent, sans donner l'équivalence. Le dossier date le calibre de 1960, mais aussi le lancement de la fabrication Roskopf chez Parrenin de 1961.")
    B['crc-860']['src'].append(CRC)
    C[-1]['src'].append(CRC)
    H('hp1640','HP 1640',1962,lig='11 ½',ech=G,hist="Un atelier d'assemblage de ce mouvement ouvre à Chapelle-d'Huin en 1971 ; le dossier parle d'un échec.")
    H('hp680','HP 680',1966,lig='6 ¾ × 8',ech=G,hist='Étudié par le Cetehor, réservé aux Ets Cupillard-Vuez-Rième-Charpier.')
    H('hpd630','HP D 630',1970,lig='6 ¾ × 8',ech=G,hist='Étudié par M. Linard, du Cetehor.')
    H('hpu833','HP U 833',1971,lig='10 ½',hist='Construit sur la base du Lorsa 238.')
    for n,l in (('6553','5 ½ × 6 ¾'),('6640 B','11 ½'),('6653','6 ¾ × 8'),('6060','6 ¾ × 8'),('6870','8 ¾'),('6881','10 ½')):
        c('parrenin-hp'+n.replace(' ','').lower(),'HP '+n,'Parrenin (groupe Remex)','France',(1980,1992,'Entre décembre 1980 et 1992','b'),Q,[PAR,REM],lieu=V,lig=l,hist="Famille à quartz analogique développée avec le Cetehor après la reprise par Remex.",note="Le premier mouvement à quartz de Parrenin sort en décembre 1980 et l'activité cesse en 1992. La date propre à ce calibre n'est pas donnée.")
    # Cattin
    for i in ('cattin-c66','cattin-c66-base'):
        x=B[i];x.update(y0=1966,an='À partir de 1966',cert='a',lieu=MO);x['src'].append(CAT)
        x['hist']+=' Destiné aux montres extra-plates pour hommes.'
    B['cattin-c66'].update(cert='b',note=B['cattin-c66'].get('note','')+" L'année 1966 est celle du C 66 ; la date de la version à calendrier n'est pas précisée.")
    c('cattin-c64','C 64','Cattin (Mortima)','France',an(1964),M,[CAT],lieu=MO,ech=G,hist='Destiné aux montres de femme.')
    for n in ('80','81'): c('cattin-c'+n,'C '+n,'Cattin (Mortima)','France',an(1983),Q,[CAT],lieu=MO,hist='Mouvement à quartz élaboré par le Cetehor.')
    # Cupillard-Rième, Montres Espéranto
    ap=dict(y0=1971,an='Après la fusion de 1971',cert='b',lieu=MO)
    for i in ('860','862','863'):
        x=B['crc-'+i];x.update(ap)
        if CRC not in x['src']: x['src'].append(CRC)
        x['hist']+=" Développé avec le Cetehor pour Cupillard-Rième, après le CRC 680."
        x['note']=(x.get('note','')+" Les sources se contredisent sur l'échappement : à goupilles selon la fiche technique, à ancre selon le dossier de l'usine. Le dossier donne l'ordre des calibres mais pas leur année.").strip()
    c('crc-680','CRC 680','Montres Esperanto','France',(1971,None,'Après la fusion de 1971','b'),M,[CRC],lieu=MO,fn='Heures, minutes, seconde au centre',hist="Remplace un premier mouvement à petite seconde. Suivi du CRC 860.",note="Le dossier donne l'ordre des calibres mais pas leur année.")
    c('crc-80','CRC 80','Montres Esperanto','France',(None,None,'','c'),M,[F('CRC_80.pdf','Fiche technique Montres Esperanto CRC 80')],lieu=MO,lig='6 ¾ × 8',dim='15,32 × 17,8 mm',f=18000,ech=G,fn='Heures, minutes')
    f96=F('CRC_960-21_962-21_963-21.pdf','Fiche technique Montres Esperanto CRC 960/21, 962/21, 963/21')
    for n,x in (('960',''),('962',', date'),('963',', jour, date')):
        c(f'crc-{n}-21',f'CRC {n}/21','Montres Esperanto','France',(None,None,'','c'),M,[f96],lieu=MO,lig='10 ½',d=23.3,f=21600,ech='Ancre',fn='Heures, minutes, seconde au centre'+x)
    # Quartz : Montrelec, Framelec, Isa
    for n,t in (('61 NU','numérique (LCD)'),('73 NU','numérique (LCD)'),('74 CH','numérique (LCD)'),('71 AN','analogique')):
        c('montrelec-mtc'+n.replace(' ','').lower(),'MTC '+n,'Montrelec','France',(1977,None,'À partir de 1977','b'),Q,[CRC],lieu=MO,fn='Affichage '+t,hist="Montrelec, fondée en 1971 pour étudier un quartz analogique, devient en 1977 une petite unité de production. Intégrée à Framelec en 1980.",note="1977 est l'année où la production commence chez Montrelec, pas une date propre au calibre.")
    for n in ('205','305'):
        c('framelec-fr'+n,'FR '+n,'Framelec','France',(1980,None,'Début des années 1980','b'),Q,[CRC],lieu=MO,hist='Développé dans les ateliers de Framelec, avec des composants suisses.')
    c('isa-1198','1198','Isa France','France',(1984,None,'À Villers-le-Lac après décembre 1984','b'),Q,[ISA],lieu=V,lig='11 ½',fn='Affichage analogique',hist="Produit à 200 millions d'exemplaires selon le dossier.",note="Étudié en Suisse, à la Fabrique d'Ébauches de Sonceboz, et d'abord produit chez Isa Swiss.")
    c('isa-855','855','Isa France','France',(1997,None,'Attesté en 1997','b'),Q,[ISA],lieu=V,lig='6 ¾ × 8',hist='Présenté comme un chronomètre à quartz.')
    # Fusion de 1967 et réduction de la gamme
    c('cupillard-vc256','VC 256','Cupillard','France',(None,1969,"Jusqu'en 1969 (début à trouver)",'b'),M,[FEB],lieu=V,hist='Abandonné quand France Ébauches ramène sa gamme de 12 à 5 modèles.')
    for i in ('jeambrun-ps31','jeambrun-23d'):
        B[i].update(y1=1969,an="Jusqu'en 1969 (début à trouver)",cert='b');B[i]['src'].append(FEB)
        B[i]['hist']+=' Abandonné quand France Ébauches ramène sa gamme de 12 à 5 modèles.'
    def note(i,t,s): B[i]['note']=(B[i].get('note','')+' '+t).strip();B[i]['src'].append(s)
    note('fe-68',"Les sources se contredisent sur l'origine : le dossier du mouvement le rattache au Femga 68, celui de l'entreprise au TE 68 redessiné par Fernand Zangiacomi, de Technic Ébauche.",FEB)
    note('fe-8121',"Prototype de 1977-1978. Le dossier de l'entreprise fait débuter la fabrication en 1982, alors que la fiche technique date de 1980.",FEB)
    note('fe-6320',"Prototype de 1977-1978, fabrication à partir de 1982 selon le dossier de l'entreprise.",FEB)
EV4=[[1941,"Robert Bouchet et Clément Burth créent l'Horlogerie de Savoie (Lorsa) à Annemasse",PAR[1]],
[1950,'Cattin commence à fabriquer ses propres mouvements à Morteau',CAT[1]],
[1953,"Faillite du groupe Marius Anguenot (Judex) ; sa Fabrique d'Ébauches de Maîche devient Technic Ébauche",TEC[1]],
[1964,"Parrenin et Lorsa (Annemasse) signent des accords de coopération, en 1964-1965",PAR[1]],
[1967,"Parrenin et Lorsa fondent Lorfrance à parts égales ; un autre dossier la date de 1964-1965",PAR[1]],
[1970,'Cupillard-Vuez-Rième et Charpier créent Montres Espéranto (CRC) à Morteau, le 11 mars',CRC[1]],
[1974,'Parrenin est placé en redressement judiciaire',PAR[1]],[1977,'Remex, de Hong Kong, reprend Parrenin',PAR[1]],
[1980,'Lorsa disparaît',PAR[1]],[1984,'Isa France ouvre à Villers-le-Lac, le 4 décembre',ISA[1]],
[1990,'Cattin dépose son bilan le 17 avril ; Parrenin arrête les mouvements mécaniques',CAT[1]],
[1992,'Parrenin cesse son activité',REM[1]],[1997,'Fermeture définitive de Cattin',CAT[1]],
[2012,"Le groupe Swatch annonce la fermeture de la Sefea à Annemasse",SEF[1]]]
