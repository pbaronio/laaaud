import re,sys
site='/home/claude/v6/site/'
T=sys.argv[1] if len(sys.argv)>1 else 'template.html'
O=sys.argv[2] if len(sys.argv)>2 else 'index.html'
s=open(site+T).read()
b=open('/home/claude/v6/logo_badge.svg').read()
l=open('/home/claude/v6/logo_letters.svg').read()
it=open(site+'img/italy.svg').read()
it=re.sub(r'<!--.*?-->','<desc>Mappa: @svg-maps/italy (CC BY 4.0)</desc>',it,flags=re.S)
NM={'abruzzo':'Abruzzo','aosta-valley':'Valle d’Aosta','apulia':'Puglia','basilicata':'Basilicata','calabria':'Calabria','campania':'Campania','emilia-romagna':'Emilia-Romagna','friuli-venezia-giulia':'Friuli Venezia Giulia','lazio':'Lazio','liguria':'Liguria','lombardy':'Lombardia','marche':'Marche','molise':'Molise','piedmont':'Piemonte','sardinia':'Sardegna','sicily':'Sicilia','trentino-south-tyrol':'Trentino-Alto Adige','tuscany':'Toscana','umbria':'Umbria','veneto':'Veneto'}
def f(m):
    i=m.group(1);n=NM[i]
    return f'id="{i}" class="reg" tabindex="0" role="button" aria-pressed="false" aria-label="{n}" data-tip data-tip-label="{n}"'
it=re.sub(r'id="([a-z-]+)"',f,it)
it=it.replace('<svg ','<svg role="group" aria-label="Mappa d’Italia con i creator Laaaud" ',1)
out=s.replace('{{LOGO_BADGE}}',b).replace('{{LOGO_LETTERS}}',l).replace('{{ITALY_SVG}}',it)
if O!='index.html':
    out=out.replace('src="img/','src="../img/').replace('url(fonts/','url(../fonts/').replace("'img/","'../img/").replace('<head>','<head><meta name="robots" content="noindex">',1)
    import os; os.makedirs(os.path.dirname(site+O),exist_ok=True)
open(site+O,'w').write(out)
print('built',len(out))
