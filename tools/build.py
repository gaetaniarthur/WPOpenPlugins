"""Generate both languages using only Python's standard library."""
from pathlib import Path
import json, html

OUT = Path(__file__).resolve().parents[1] / 'docs'
BASE = 'https://gaetaniarthur.github.io/WPOpenPlugins/'
GH = 'https://github.com/gaetaniarthur/'
REPO = GH+'WPOpenPlugins'
pages = []
def icon(name):
    paths = {'seo':'M16 16l5 5M19 10.5a8.5 8.5 0 1 1-17 0 8.5 8.5 0 0 1 17 0M6 12l3-3 2 2 4-4',
             'sentinel':'M12 2L3 6v6q0 6 9 10 9-4 9-10V6ZM8 12l3 3 5-6',
             'speed':'M14 2L3 14h8l-1 8 11-13h-8Z',
             'arrow':'M4 12h16m-7-7 7 7-7 7','out':'M5 19L19 5M6 5h13v13'}
    size = 29 if name in plugins else 18
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[name]}"/></svg>'

github = '<svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .7a11.6 11.6 0 0 0-3.7 22.6c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.5-1.4-1.3-1.7-1.3-1.7-1-.8.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.8.4-1.3.8-1.6-2.6-.3-5.4-1.3-5.4-5.8 0-1.3.5-2.4 1.3-3.2-.2-.3-.6-1.5.1-3.2 0 0 1-.3 3.3 1.2a12 12 0 0 1 6 0C17.5 4.8 18.5 5 18.5 5c.7 1.7.3 2.9.1 3.2.8.8 1.3 1.9 1.3 3.2 0 4.5-2.8 5.5-5.4 5.8.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A11.6 11.6 0 0 0 12 .7"/></svg>'
plugins = {
'seo':('SEO','SEO','SEO','v0.19.4',
'Edit search previews, build structured data and track clicks with Search Console and GA4.',
'Edite prévias de busca, crie dados estruturados e acompanhe resultados com Search Console e GA4.',
'Requires PHP 8.3+, DOM, mbstring and Sodium. In WordPress, upload seo-maxxing.zip under Plugins → Add New. Activate SEO Maxxing Open Source. Use one SEO plugin at a time. Google connections are optional.',
'Requer PHP 8.3+, DOM, mbstring e Sodium. Em Plugins → Adicionar plugin, envie seo-maxxing.zip. Ative o SEO Maxxing Open Source. Use um plugin de SEO por vez. As conexões com o Google são opcionais.',
'/releases/download/v0.19.4/seo-maxxing.zip'),
'sentinel':('Sentinel','Security','Segurança','Linux + nginx',
'Protect logins with two-factor authentication and monitor file and database changes on the host.',
'Proteja logins com autenticação em dois fatores e monitore arquivos e banco de dados no servidor.',
'This project combines WordPress MU plugins, an nginx login gate and a Linux host watcher. You need server access. Try the Docker Compose lab before following the deployment guide. Keep a recovery session open while testing login changes.',
'O projeto combina MU-plugins, controle de acesso no nginx e monitoramento no Linux. Exige acesso ao servidor. Experimente o laboratório Docker Compose antes de seguir o guia. Mantenha uma sessão de recuperação aberta ao testar o login.',
'#deploy'),
'speed':('Speed','Performance','Desempenho','v1.3.0',
'Defer JavaScript, lazy-load media and add optional nginx page caching for faster WordPress pages.',
'Adie scripts, carregue mídia sob demanda e use o cache opcional de páginas no nginx.',
'Start with the WordPress plugin on PHP 8.1+ and WordPress 6.5+. Upload the ZIP from Releases and test one change at a time. Page caching needs nginx configuration. Server-side minification and critical CSS have separate setup steps.',
'Comece com o plugin para WordPress 6.5+ e PHP 8.1+. Envie o ZIP da versão e teste uma alteração por vez. O cache de páginas exige configuração do nginx. A minificação no servidor e o CSS crítico têm etapas próprias.',
'/releases/download/v1.3.0/wp-openspeed-1.3.0.zip')}
guides = {
'seo':('changing-a-permalink','Changing a permalink without losing the trail','Como trocar um link permanente sem perder o caminho',[
('Record the old address','An article is moving from /news/coffee/ to /guides/coffee/. Save the original URL and its canonical link. Check which pages link to it and whether it already redirects. Keep a database backup before changing the slug.',
'Registre o endereço antigo','Um artigo vai de /noticias/cafe/ para /guias/cafe/. Salve a URL original e o link canônico. Veja quais páginas apontam para ela e se já existe redirecionamento. Faça backup do banco antes de alterar o slug.'),
('Test the redirect','On a staging copy, change the slug and check what WordPress already does. If needed, add one permanent 301 rule. Open the old path with ?utm_source=newsletter and check the Location header in the browser’s Network panel. The destination should keep the campaign and return 200 in one hop.',
'Teste o redirecionamento','Em uma cópia, altere o slug e confira o comportamento do WordPress. Se necessário, adicione uma regra 301 permanente. Abra o endereço antigo com ?utm_source=newsletter e confira o cabeçalho Location na aba Rede do navegador. O destino deve preservar a campanha e retornar 200 após um único salto.'),
('Check the signals','Update internal links to point straight to the new page. Check the canonical link and sitemap after the page cache refreshes. After publishing, revisit the 404 monitor for missed variations.',
'Confira os sinais','Atualize os links internos para apontar direto à nova página. Após a renovação do cache, confira o canônico e o sitemap. Depois de publicar, procure variações esquecidas no monitor 404.')]),
'sentinel':('login-recovery','A recovery checklist before enabling two-factor login','O que conferir antes de ativar o login em dois fatores',[
('Prepare a fallback','Use a staging copy. Confirm which administrator can restore the server configuration outside WordPress. Document who holds recovery material and keep it outside the repository. Never paste authentication codes in an issue.',
'Prepare a recuperação','Use uma cópia de testes. Confirme quem consegue restaurar a configuração do servidor fora do WordPress. Documente a responsabilidade pela recuperação e guarde os dados fora do repositório. Nunca publique códigos de autenticação em uma issue.'),
('Use two sessions','Keep the current admin session open. Enroll a test account and sign in from a separate browser profile. Check the clock on the phone and server if valid time-based codes fail.',
'Use duas sessões','Mantenha a sessão administrativa aberta. Configure uma conta de teste e entre por outro perfil do navegador. Se códigos temporários válidos falharem, confira os relógios do celular e do servidor.'),
('Rehearse losing the device','Follow the documented recovery process in the lab. Verify that you can enroll a replacement device and revoke the previous one. Record the outcome without saving sensitive values.',
'Simule a perda do aparelho','Siga o procedimento de recuperação no laboratório. Confira se consegue cadastrar outro dispositivo e revogar o anterior. Registre o resultado sem guardar valores sensíveis.')]),
'speed':('measure-page-cache','How to tell whether a page cache actually helps','Como medir o efeito do cache de páginas',[
('Choose a repeatable page','Pick a public article with a stable layout. In a signed-out browser, open the Network panel and disable the browser cache. Keep the same device, region and network settings for each run.',
'Escolha uma página estável','Abra um artigo público com layout estável em uma janela sem login. Na aba Rede, desative o cache do navegador. Mantenha o mesmo dispositivo, região e configuração de rede em cada rodada.'),
('Separate cold and warm visits','On staging, clear only the test page cache and load it once. Record the document’s waiting time and the cache header if available. Reload five times and compare the median waiting time with five runs without page caching. A CDN can serve its own cached copy, so record which layer answered.',
'Separe a primeira visita das seguintes','No laboratório, limpe o cache apenas da página de teste e abra a URL. Anote a espera pelo documento e o cabeçalho de cache, se disponível. Recarregue cinco vezes e compare a mediana com cinco acessos sem cache de página. Uma CDN pode servir outra cópia. Registre qual camada respondeu.'),
('Check freshness','Edit the article title on staging. Reload as a visitor and check that the change appears. Confirm that signed-in views and personalized pages never appear in the public response before enabling the cache on the live site.',
'Confira a atualização','Edite o título no laboratório. Recarregue como visitante e veja se o texto mudou. Antes de ativar o cache no site, confirme que telas autenticadas e páginas personalizadas nunca aparecem na resposta pública.')])}
def build(pt):
    def t(a,b): return b if pt else a
    lang=t('en','pt-BR')
    home=t('','pt-br/')
    def page(path,title,desc,body,kind='CollectionPage'):
        here=home+path
        root='../'*here.count('/') or './'
        local=root+home
        url=BASE+here
        pages.append(url)
        alt=root+t('pt-br/','')+path
        langs=''.join(f'<link rel="alternate" hreflang="{lng}" href="{BASE}{prefix}{path}">' for lng,prefix in [('en',''),('pt-BR','pt-br/'),('x-default','')])
        brand=f'<a class="brand" href="{local}"><img src="{root}assets/mark.svg" alt="" width="36" height="36"><span>WP<b>Open</b>Plugins</span></a>'
        data={'@context':'https://schema.org','@type':kind,'name':title,'url':url,'inLanguage':lang,'description':desc}
        if kind=='Article': data.update(headline=title,author={'@type':'Person','name':'gaetaniarthur','url':GH.rstrip('/')})
        out=OUT/here
        out.mkdir(parents=True,exist_ok=True)
        (out/'index.html').write_text(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | WPOpenPlugins</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">{langs}
<meta property="og:title" content="{html.escape(title)} | WPOpenPlugins"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="{'article' if kind=='Article' else 'website'}"><meta property="og:image" content="{BASE}assets/social.png">
<link rel="icon" href="{root}assets/mark.svg"><link rel="stylesheet" href="{root}assets/site.css">
<script type="application/ld+json">{json.dumps(data)}</script></head>
<body><header><nav class="wrap">{brand}<div class="links"><a href="{local}#plugins">Plugins</a><a href="{local}#guides">{t('Guides','Guias')}</a><a href="{local}#contribute">{t('Contribute','Contribua')}</a>
<a class="lang" hreflang="{t('pt-BR','en')}" href="{alt}">{t('PT-BR','EN')}</a><a class="btn" aria-label="GitHub" href="{REPO}">{github}<span>GitHub</span></a></div></nav></header>
<main>{body.replace('ROOT/',root).replace('HOME/',local)}</main>
<footer><div class="wrap">{brand}<a href="{REPO}/blob/main/SECURITY.md">{t('Security','Segurança')}</a><a href="{BASE}sitemap.xml">Sitemap</a><a href="{GH.rstrip('/')}">@gaetaniarthur ↗</a></div></footer></body></html>''',encoding='utf8')
    cards=entries=''
    for key,p in plugins.items():
        name='WP Open'+p[0]
        repo=GH+'WPOpen'+p[0]
        label=p[1+pt]
        desc=p[4+pt]
        guide=guides[key]
        heading=guide[1+pt]
        link='guides/'+guide[0]+'/'
        path='plugins/'+key+'/'
        badge=f'<span class="symbol">{icon(key)}</span>'
        cards+=f'''<a class="card {key}" href="{path}"><div class="row">{badge}<span class="tag">{label}</span></div>
<h3>{name}</h3><p>{desc}</p><div class="go">{t('View plugin','Conhecer plugin')} {icon('arrow')}<span class="ver">{p[3]}</span></div></a>'''
        entries+=f'<a class="entry {key}" href="{link}"><span class="tag">{label}</span>{heading}{icon("arrow")}</a>'
        start=f'<div class="wrap"><article class="{key}"><a class="back" href="HOME/">← WPOpenPlugins</a><div class="tag">{badge}{label}</div>'
        btn=t('Deployment guide','Guia de implantação') if key=='sentinel' else t('Download ZIP','Baixar ZIP')
        page(path,name+' · '+label+t(' for WordPress',' para WordPress'),desc,start+f'''
<h1>{name}</h1><p>{desc}</p><div class="actions"><a class="btn primary" href="{repo+p[8]}">{btn} {icon('out')}</a><a class="btn" href="{repo}">{github} GitHub</a></div>
<h2>{t('Getting started','Primeiros passos')}</h2><p>{p[6+pt]}</p>
<p><a href="{repo+t('','/blob/main/README.pt-BR.md')}">{t('Read the documentation','Ler a documentação')} ↗</a></p>
<aside><p>{t('Field guide','Guia prático')} · <a href="HOME/{link}">{heading}</a></p></aside></article></div>''','WebPage')
        content=''.join(f'<h2>{row[2*pt]}</h2><p>{row[2*pt+1]}</p>' for row in guide[3])
        page(link,heading,guide[3][0][1+2*pt],start+f'<h1>{heading}</h1>{content}<aside><p><a href="HOME/{path}">{name} →</a></p></aside></article></div>','Article')
    intro=t('Free, open-source plugins for SEO, security, performance and more. Choose the tools you need and explore the code behind them.','Plugins gratuitos e de código aberto para SEO, segurança, desempenho e muito mais. Escolha suas ferramentas e conheça o código.')
    page('',t('Free Open Source WordPress Plugins','Plugins gratuitos e de código aberto para WordPress'),intro,f'''
<div class="hero"><div class="wrap"><div><div class="kicker">{t('Open source · Community built','Código aberto · Comunidade')}</div>
<h1>{t('WordPress plugins,','Plugins WordPress,')}<br><em>{t('open by design.','código aberto.')}</em></h1>
<p class="lead">{intro}</p><div class="actions"><a class="btn primary" href="#plugins">{t('Explore plugins','Ver plugins')} {icon('arrow')}</a><a class="btn" href="#guides">{t('Read the guides','Ler os guias')}</a></div></div>
<img class="art" src="ROOT/assets/stack.svg" width="520" height="404" alt=""></div></div>
<section id="plugins" class="wrap"><div class="kicker">{t('The collection','A coleção')}</div><h2>{t('Choose your plugin','Escolha seu plugin')}</h2><div class="grid">{cards}</div></section>
<div class="guides"><section id="guides" class="wrap"><div class="kicker">{t('Field notes','Na prática')}</div><h2>{t('WordPress guides','Guias de WordPress')}</h2>{entries}</section></div>
<section class="wrap invite" id="contribute"><div><div class="kicker">{t('Contribute','Contribua')}</div><h2>{t('What should we build next?','O que vamos criar agora?')}</h2></div><div><p>{t('Suggest a plugin, share a test case or improve a guide. A clear description of a problem is a great first contribution.','Sugira um plugin, compartilhe um teste ou melhore um guia. Descrever bem um problema já é uma ótima primeira contribuição.')}</p>
<div class="actions"><a class="btn primary" href="{REPO}/issues/new">{t('Share an idea','Enviar ideia')} {icon('out')}</a><a class="btn" href="{REPO}/blob/main/CONTRIBUTING.md">{t('How to help','Como ajudar')}</a></div></div></section>''')
if __name__=='__main__':
    build(False)
    build(True)
    (OUT/'.nojekyll').touch()
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in pages)+'</urlset>\n','utf8')
