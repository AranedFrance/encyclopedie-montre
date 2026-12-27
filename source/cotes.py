"""Cotes de pièces lisibles sans ambiguïté sur les fiches d'origine (27/12/2026). Appelé par donnees.py.
q : numéro de pièce -> {D diamètre, T diamètre du trou, H hauteur, E épaisseur, L longueur, F filetage (mm), B code de la pierre tel qu'imprimé, note}
Les fiches donnent beaucoup d'autres chiffres, mais décalés dans le texte des scans : ils ne sont pas repris."""
b233={'770':dict(H='1,9',E='0,085 à 0,0875',L='370 à 380'),'401':dict(F='0,9'),'705':dict(D='5,45',T='0,5'),'730':dict(H='1',T='0,42',note='Distance de cheville : 0,9 mm.'),
 '721':dict(D='9,75',T='0,85',note='Hauteur de serge : 0,58 mm.'),'240':dict(note="Diamètre de la portée d'aiguille : 0,7 mm."),'250':dict(note="Diamètre de la portée d'aiguille : 1,4 mm.")}
ps33={'770':dict(H='1,45',E='0,0975 à 0,1025',L='320 à 340'),'401':dict(F='0,9 à 1'),'240':dict(note="Diamètre de la portée d'aiguille : 0,8 mm."),
 '601':dict(B='G 51,5-130'),'602':dict(B='G 71,5-120'),'605':dict(B='G 17,5-130'),'605/1':dict(B='B 17,5-90'),'606':dict(B='G 17,5-100'),'610':dict(B='G 17,5-130'),'610/1':dict(B='B 17,5-90'),'611':dict(B='G 25,5-100'),
 '615':dict(B='G 12-90'),'615/1':dict(B='B 12-90'),'616':dict(B='G 12-90'),'616/1':dict(B='B 12-90'),'620':dict(B='G 12-90'),'621':dict(B='G 12-90'),'630':dict(B='OB 10-90'),'631':dict(B='OB 10-90')}
b56={'605':dict(B='17,5 × 90 × 20'),'606':dict(B='15,5 × 100 × 27'),'610':dict(B='15,5 × 90 × 22'),**{n:dict(B='12 × 90 × 22') for n in ('615','616','620','621')}}
hp90={'770':dict(H='1,45',E='0,105',L='310'),'401':dict(F='0,9'),'721':dict(D='9,6',T='0,85',note='Balancier à vis. Hauteur de serge : 0,65 mm.'),'705':dict(D='5,45',T='0,45'),'730':dict(H='0,8',T='0,35',note='Distance de cheville : 0,75 mm.')}
re50={'721':dict(D='7,5'),'4.929':dict(D='7,9',H='5,35',note='Pile de 1,55 V.'),'405':dict(F='0,9'),'602':dict(B='G 50-110'),**{n:dict(B='G 12-90') for n in ('605','606','610','611')}}
r184={'4.929':dict(D='11,6',H='4,2')}
Q={'fe-233-60':b233,'fe-233-66':b233,'fe-233-67a':b233,'jeambrun-ps33c':ps33,'parrenin-hp90':hp90,'lip-re50':re50,'lip-r184':r184,**{'fe-'+n:b56 for n in ('5601','5602','5606','5611','5612','5616')}}
def ajoute(C):
    for x in C:
        q=Q.get(x['id'])
        if not q: continue
        if x['id']=='jeambrun-ps33c': x['p']=x['p']+[n for n in q if n not in x['p']]
        for n in q: assert n in x['p'],(x['id'],n)
        x['q']=q
