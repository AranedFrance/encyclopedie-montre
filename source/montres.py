"""Lot 3 : calibres repérés dans des montres, et montres équipées (27/12/2026). Appelé par donnees.py.
MONTRES : id du calibre -> [(montre, année ou période, source)] ; année vide si la source n'en donne pas."""
EW='https://electric-watches.co.uk/makers/';J='https://17jewels.info/movements/l/lorsa/lorsa-'
MO='https://monochrome-watches.com/';WW='https://wornandwound.com/'
S={
'ps':['Chronopedia, Lip Nautic-Ski','https://chronopedia.club/LIP_Nautic-Ski'],
'cw':['Crazy Watches, Super Nautic-Ski','https://www.crazywatches.pl/lip-r184-datolip-super-nautic-ski-electric-1973'],
'rm':['Crazy Watches, Lip R 53 Rudi Meyer','https://www.crazywatches.pl/lip-r53-rudi-meyer-electric-1974'],
'dr':['Drouot, Mach 2000 réf. 43770','https://drouot.com/en/l/15856697'],
'gdg':['Auction.fr, vente Artcurial, lot 318','https://www.auction.fr/en-US/lot/lip-montre-bracelet-electronique-en-or-18k-750-portee-par-le-general-de-gaulle-calibre-r-79455736'],
'dum':['Deutsches Uhrenmuseum, inventaire 2003-092','https://bawue.museum-digital.de/pdf/object/29880.pdf?lang=en'],
't18':['Lip, histoire du T18','https://lip.fr/en/content/20-t18-original'],
't18b':['Europa Star, le T18','https://www.europastar.com/time-keeper/1004114823-the-t18-by-french-brand-lip-makes-a-grand-return.html'],
'cc':['Caliber Corner, Lorsa P 62','https://calibercorner.com/lorsa-caliber-p62/'],
'cat':['Catawiki, annonce 85592475','https://catawiki.com/el/l/85592475-aurore-villeret-luxe-french-ebauches-vintage-gmt-diver-xxl-cal-lorsa-p75-1970-1979'],
'mk':['Marketilio, annonce Chanor','https://marketilio.com/product/vintage-chanor-besancon-mens-diver-watch-lorsa-p75'],
'v72':['Worn & Wound, Valjoux 72',WW+'chronography-9-valjoux-72-the-drivers-engine/'],
'rv':['Revolution, Valjoux 72','https://revolutionwatch.com/valjoux-72-a-chronograph-in-a-million/'],
'tag':['TAG Heuer, histoire de l\'Autavia','https://tagheuer.com/us/en/vintage-collection/vintage-heuer-autavia.html'],
'zen':['Time and Watches, histoire de l\'El Primero','https://www.timeandwatches.com/p/the-history-of-zenith-el-primero.html'],
'c11':['Monochrome, histoire du Calibre 11',MO+'calibre-11-history-iconic-movement-and-its-evolution-in-depth/'],
'sk':['Worn & Wound, calibres Seiko et Citizen',WW+'chronography-10-three-excellent-vintage-calibers-seiko-citizen/'],
'cs':['Caliber Corner, Seiko 6139B','https://calibercorner.com/seiko-caliber-6139b'],
'b21':['Watch-Wiki, Beta 21','https://www.watch-wiki.net/doku.php?id=Beta_21'],
'un':['Monochrome, Unitas 6497 et 6498',MO+'history-eta-unitas-6497-and-6498-hand-wound-lepine-savonette-movements-technical-guide'],
'et':['Monochrome, histoire de l\'ETA 2824',MO+'the-history-of-the-eta-2824-the-mundane-calibre-that-shaped-the-industry/'],
'ven':['Electric Watches, Ventura','https://electric-watches.co.uk/?p=1379'],
'vh':['Electric Watches, Van Horn',EW+'hamilton/hamilton-electrics/hamilton-van-horn'],
'van':['Electric Watches, Vantage',EW+'hamilton/hamilton-electrics/hamilton-vantage/'],
'met':['Electric Watches, Meteor',EW+'hamilton/hamilton-electrics/hamilton-meteor/'],
'a218':['Electric Watches, Accutron 218',EW+'accutron/accutron-218/'],
}
MONTRES={
'lip-t18':[('Lip T18 en or offerte à Winston Churchill','1948','t18b')],
'lip-43ac':[('Montres de gousset Lip','','IM25005346')],
'lip-r27':[('Lip Electronic en or, portée par le général de Gaulle selon la maison de vente','1958','gdg'),('Lip Electronic du musée de Furtwangen','Vers 1958','dum')],
'lip-r148':[('Lip Mach 2000 réf. 43770, dessin de Roger Tallon','Vers 1975','dr')],
'lip-r184':[('Lip Nautic-Ski','1967','ps'),('Lip Super Nautic-Ski','Vers 1972 à 1976','cw'),('Lip Electronic « montre du Général de Gaulle »','Assemblée en 1985','IM25005314')],
'lip-r53':[('Lip R 53, dessin de Rudi Meyer','1974','rm')],
'valjoux-7734':[('Lip Mach 2000 chronographe réf. 43 820, dessin de Roger Tallon','1975 ou 1976','IM25005315')],
'parrenin-hp40':[('Codhor, montre de gousset','Vers 1980','IM25005316'),('Lip, montre de gousset (R 167)','','IM25005346')],
'parrenin-hpx40':[('Lip, montre de gousset (R 167)','','IM25005346'),('Fabior-Watch squelette, base HP 40 ou HP X 40','À partir de 1980','IM25005335'),('Waltham, marché américain','','IM25005342')],
'fe-4611':[('Relliac automatique','Vers 1980','IM25005317')],
'judex-50':[('Relliac','1970-1975','IM25005318')],
'fe-11500':[('Codhor quartz','Vers 1980','IM25005319')],
'fe-68':[('Selhor, montre de femme','1970-1975','IM25005320'),('Relliac, montre de femme','Vers 1970-1975','IM25005321'),('Roch','Années 1970','IM25005322')],
'cupillard-55':[('Relliac, montre de femme plaquée or','Années 1950 ou 1960','IM25005321')],
'fe-233-60':[('Fidus, montre de plongée','1970-1975','IM25005323')],
'jeambrun-27dc':[('Edma, montre de plongée','1970-1975','IM25005324')],
'puw-1561d':[('Edma Digital','1970-1975','IM25005325')],
'fe-233-68':[("Edma, montre d'enfant",'1970-1975','IM25005326')],
'parrenin-u':[('Radia','Années 1920 ou 1930','IM25005333')],
'parrenin-t':[('Établissements Victor Mougin (16 lignes)','1924','IM25005332'),('Ernest Magnin, Besançon (18 lignes)','Première moitié du XXe siècle','IM25005341')],
'parrenin-24l':[('Régulateur de cheminot','Avant la Première Guerre mondiale','IM25005334')],
'parrenin-hp60g':[('Anker 01, par Wilhelm Eppler','Années 1960 ou 1970','IM25005336')],
'parrenin-hp90':[('Manufrance (HP 901)','Milieu du XXe siècle','IM25005337')],
'anguenot-19':[('Régulateur français','1922-1928','IM25005340')],
'lorsa-p62':[('Evero, montre d\'homme','',('17jewels, Lorsa P 62',J+'p62/'))]+[(m,'','cc') for m in ('Rodex','Baron','Elves','Clyda','Vog','Dilecta','Chilex')],
'lorsa-p75':[('Aurore Villeret, plongée GMT','Années 1970','cat'),('Chanor Besançon, plongée','Années 1960','mk')],
'lorsa-p76':[('EBF Automatic','',('17jewels, Lorsa P 76',J+'p76/'))],
'lorsa-14':[(m,'',('17jewels, Lorsa 14',J+'14/')) for m in ('Bisor 310, montre de femme','Rio, montre de femme')],
'lorsa-81':[('Prätina, montre de femme','',('17jewels, Lorsa 81',J+'81/'))],
'lorsa-82':[('Yema Sous Marine, plongée pour femme','',('17jewels, Lorsa 82',J+'82/'))],
'lorsa-8f':[(m+', montre de femme','',('17jewels, Lorsa 8 F',J+'8f/')) for m in ('Esco','Kiple','Sepo','Pallas Ormo','Ormo')],
'lorsa-8fa':[(m+', montre de femme','',('17jewels, Lorsa 8 FA',J+'8fa/')) for m in ('Apolo','Tutima')],
'lorsa-8fb':[('Pallas Ormo, montre de femme','',('17jewels, Lorsa 8 FB',J+'8fb/'))],
'lorsa-237bc':[('HF, montre d\'homme','',('17jewels, Lorsa 237 BC',J+'237bc/'))],
'lorsa-238a':[('Corocraft','',('17jewels, Lorsa 238 A',J+'238a/'))],
'lorsa-514a':[(m+', montre de femme','',('17jewels, Lorsa 514 A',J+'514a/')) for m in ('Isoma','Juta')],
'valjoux-72':[('Breitling Navitimer 806, premières séries','1954 à 1956','v72'),('Heuer Autavia 2446','1962 à 1967','tag'),('Heuer Autavia 2446C','1967 ou 1968 à 1972','tag'),('Rolex Daytona, dont la 6239 (calibres 722-1 puis 727)','De 1961 à 1988 selon la source','v72'),('Rolex 6238','','v72'),('Heuer Carrera et Camaro','Années 1960','v72'),('Heuer 2543 à triple calendrier (72C)','','v72'),('Rolex « Jean-Claude Killy » (72C)','','rv'),('Abercrombie & Fitch Seafarer (721)','','v72')],
'unitas-6497':[('Panerai Luminor, références 5218','','un'),('Omega Seamaster Aqua Terra à remontage manuel (calibre 2201)','2003 à 2010','un'),('Maurice Lacroix Masterpiece Skeleton ML 7048','','un'),('Chronoswiss Timemaster CH 6233','','un')],
'hamilton-500':[('Hamilton Ventura','1957','ven'),('Hamilton Van Horn','1957','vh'),('Hamilton Vantage','1958','van')],
'hamilton-500a':[('Hamilton Meteor (500A ou 505)','1960','met'),('Hamilton Vantage, certains exemplaires','','van')],
'hamilton-505':[('Hamilton Meteor (500A ou 505)','1960','met'),('Hamilton Vantage, certains exemplaires','','van')],
'accutron-218':[('Accutron Deep Sea (2182)','','a218'),('Accutron Snorkel (2182)','','a218'),('Accutron Mickey Mouse (2182)','','a218'),('Accutron Astronaut Mark II (2185, GMT)','','a218')],
'zenith-3019':[('Zenith El Primero A384','1969','zen'),('Zenith El Primero A386','1969','zen'),('Zenith El Primero A385','Vers 1971','zen'),('Zenith AH 781','1971','zen')],
'calibre-11':[('Heuer Carrera','1969','c11'),('Heuer Monaco','1969','c11'),('Heuer Autavia 1163','1969 à 1972 surtout','tag'),('Breitling Chrono-Matic','1969','c11'),('Hamilton Fontainebleau','1969','c11')],
'calibre-12':[('Heuer Autavia 1163, exemplaires suivants','','tag'),('Heuer Autavia 11630 (Calibre 12 ou 15)','À partir de fin 1972','tag')],
'seiko-6139b':[('Seiko 6139-6005','','cs'),('Seiko 6139-6002 « Pogue » (la source ne précise pas A ou B)','Portée en vol en 1973','sk')],
'seiko-6138':[('Seiko 6138-8020 « Panda »','','sk')],
'citizen-8110':[('Citizen Challenge Timer « Bullhead »','','sk')],
'seiko-35sq':[('Seiko Quartz Astron','1969','seed')],
'beta-21':[('Omega Electroquartz (calibre 1300)','','b21'),('IWC Da Vinci et International','','b21'),('Patek Philippe Cercle d\'Or','','b21'),('Rolex Quartz (320 exemplaires)','','b21'),('Bulova Accuquartz','','b21'),('Rado Quartz 8192','','b21'),('Longines Quartz-Chron','','b21'),('Bucherer Quartz','','b21'),('Piaget','','b21')],
'eta-2824-2':[('Tudor Black Bay, première génération','','et'),('Tissot Heritage 1938','','et'),('TAG Heuer Carrera et Aquaracer (Calibre 5)','','et'),('Breitling Colt, Avenger et Superocean (calibre B17)','','et')],
}
def ajoute(c,C,D,F):
    M,A='Remontage manuel','Automatique';FE='France Ébauches';V='Villers-le-Lac, Doubs'
    c('lip-t18','T 18','Lip','France',(1933,1949,'1933 à 1949','a'),M,[S['t18'],S['t18b']],dim='28,5 × 18 mm',h=4.05,hist="Mouvement de forme conçu en 1931 par André Donat à la demande de Fred Lip. La marque annonce plus de 400 000 exemplaires.")
    c('valjoux-7734','7734 (Lip R 873)','Valjoux','Suisse',(1975,None,'Attesté en 1975 ou 1976','b'),M,[D('IM25005315')],lig='14',fn='Chronographe',hist="Mouvement de chronographe utilisé par Lip sous la référence R 873. L'année de lancement chez Valjoux reste à trouver.")
    c('judex-50','Judex 50 (Sefea S 50)','Judex, puis Sefea','France',(1970,1975,'Attesté en 1970-1975','b'),M,[D('IM25005318')],lieu='Annemasse, Haute-Savoie',lig='11 ½',d=26,f=18000,r='21',ech='Ancre',choc='Incabloc',hist="Fabriqué à Annemasse. Judex, fondée en 1914 ou 1915, fait faillite en 1953 ; Sefea en est issue et passe chez Ébauches SA en 1967. Rattachée à FFB fin 2011, son activité part à Villers-le-Lac en 2012.")
    c('cupillard-55','55','Cupillard','France',(1950,1973,'Années 1950 ou 1960, encore au catalogue en 1973','b'),M,[D('IM25005321')],lieu=V,lig='5 ¼ × 8 ¾',dim='12,8 × 19,6 mm',f=18000,r='15 à 21',fn='Heures, minutes',choc="Aucun à l'origine, Incabloc sur la montre étudiée",hist='Mouvement de forme pour montres de femme.')
    c('jeambrun-27dc','27 DC','Jeambrun','France',(1970,1975,'Attesté en 1970-1975','b'),M,[D('IM25005324')],lig='11 ½',d=26,f=18000,r='17',fn='Heures, minutes, seconde au centre, date',ech='Ancre',choc='Antichoc 102',hist='Usiné à Maîche.')
    c('puw-1561d','1561 D','PUW','Allemagne',(1970,1975,'Attesté en 1970-1975','b'),A,[D('IM25005325')],lieu='Pforzheim, Allemagne',lig='11 ½',fn='Affichage digital',hist='Mouvement allemand monté dans une montre assemblée en Franche-Comté.')
    c('fe-233-68','FE 233-68',"Cupillard puis "+FE,'France',(1970,1975,'Attesté en 1970-1975','b'),M,[D('IM25005326')],lig='10 ½',d=23.7,choc='Antichoc 102',hist='Dérivé du 233-60. La fiche technique existe, sa liste de pièces reste à saisir.')
    c('parrenin-24l','24 lignes','Parrenin','France',(None,1914,'Avant la Première Guerre mondiale (début à trouver)','b'),M,[D('IM25005334')],lieu=V,lig='24',d=54.12,hist='Mouvement de gousset pour régulateur de cheminot.')
    c('parrenin-u','Modèle U','Parrenin','France',(1920,1939,'Années 1920 ou 1930','b'),M,[D('IM25005333')],lieu=V,lig='18 ½',hist="Mouvement de gousset. Un mouvement voisin de 18 lignes équipe une montre Pétolat Frères et Anguenot d'après la Première Guerre mondiale (dossier IM25005339).")
    c('parrenin-t','Modèle T','Parrenin','France',(1924,None,'Attesté en 1924','b'),M,[D('IM25005332'),D('IM25005341')],lieu=V,lig='16 ou 18',dim='36,08 ou 40,6 mm',hist='Mouvement de gousset décliné en deux tailles.')
    c('anguenot-19','19 lignes','Victor Anguenot','France',(1922,1928,'1922-1928','b'),M,[D('IM25005340')],lig='19',d=42.84,ech='Roskopf',hist='Mouvement de gousset de type Roskopf.')
    c('parrenin-hp87','HP 87','Parrenin','France',(1941,None,'Vers 1941, attesté en 1945','b'),M,[D('IM25005343')],lieu=V,lig='10 ½',d=23.7,f=18000,r='15 à 17',pr=45,ech='Ancre',hist="Existe en HP 87 TC, à grande seconde, et en 11 ½ lignes sous les noms HP 95 et HP 95 TC. Il a donné les HP 90 et HP 901.",note="Le dossier met un point d'interrogation sur 1941 et montre une seconde version à partir de 1955.")
    c('parrenin-hp60g','HP 60 G','Parrenin','France',(1965,None,'Vers 1965','b'),M,[D('IM25005336')],lieu=V,lig='11 ½',d=26,f=18000,r='17',pr=43,fn='Heures, minutes, seconde au centre, date',ech='Ancre',choc='Antichoc S 65',hist='Version à date du HP 60, créé en 1959.')
    B={x['id']:x for x in C}
    B['lip-r53']['note']="Le dossier de l'Inventaire le fait commencer en 1975 ; un collectionneur date sa montre R 53 de 1974."
    B['lip-r148']['note']=(B['lip-r148'].get('note','')+" Une Mach 2000 vendue aux enchères porte ce calibre vers 1975, donc après son remplacement en 1967.").strip()
    for i,l in MONTRES.items():
        x=B[i];x['m']=[]
        for nom,an,s in l:
            src=x['src'][0] if s=='seed' else list(s) if isinstance(s,tuple) else D(s) if s.startswith('IM') else S[s]
            x['m'].append([nom,an,*src])
