"""Generate both languages using only Python's standard library."""
from pathlib import Path
import json, html

OUT = Path(__file__).resolve().parents[1] / 'docs'
BASE = 'https://gaetaniarthur.github.io/WPOpenPlugins/'
GH = 'https://github.com/gaetaniarthur/'
REPO = GH+'WPOpenPlugins'
pages = []
plugins = {
'snippets':('Snippets','Code snippets','Trechos de código','v2.2.0',
'Add HTML, CSS and JavaScript to specific WordPress pages without editing your theme.',
'Adicione HTML, CSS e JavaScript a páginas específicas do WordPress sem editar o tema.',
'Use WordPress 6.5+ and PHP 8.1+ with mbstring. Download the release ZIP, then choose Plugins → Add New → Upload Plugin. Review imported snippets before activating them.',
'Use WordPress 6.5+ e PHP 8.1+ com mbstring. Baixe o ZIP da versão e acesse Plugins → Adicionar plugin → Enviar plugin. Revise os trechos importados antes de ativá-los.',
'/releases/download/v2.2.0/wp-opensnippets-2.2.0.zip'),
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
'snippets':('test-a-snippet','How to test a WordPress snippet before going live','Como testar um trecho de código antes de publicar no WordPress',[
('Start with a visible change','On a staging site, create an HTML snippet in OpenSnippets. Add a short line such as “Bookings open on Monday.” Choose the position before the content and limit it to your booking page.',
'Comece com uma mudança visível','Em uma cópia de testes, crie um trecho HTML no OpenSnippets. Escreva “As reservas abrem na segunda-feira.” Escolha a posição antes do conteúdo e limite a exibição à página de reservas.'),
('Check two pages and two sessions','Save in test mode. As an administrator, check that the note appears once on the booking page and stays off checkout. In a private window, it should be absent on both pages.',
'Confira duas páginas em duas sessões','Salve em modo de teste. Como administrador, confira se o aviso aparece uma vez na página de reservas e fica fora do checkout. Na janela anônima, ele deve estar ausente nas duas páginas.'),
('Test removal too','Activate the snippet on staging. Refresh your page cache and check both pages while signed out. Now disable it, refresh the cache again and confirm the note disappears. Repeat on any CDN you use.',
'Teste também a remoção','Ative o trecho na cópia de testes. Renove o cache de páginas e confira as duas páginas sem fazer login. Desative o trecho, renove o cache novamente e confirme que o aviso sumiu. Se usar uma CDN, confira também a cópia entregue por ela.')]),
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
copy = {
'snippets':[
('Customize your site without editing your theme','Add HTML, CSS or JavaScript just where you need it. Test changes privately and bring back an earlier version if something breaks.',
'Your booking calendar belongs on the booking page','A calendar can help a visitor book a call. Loading its script on every page makes everyone else download it too, including people trying to check out.',
'With OpenSnippets, choose the pages that need the widget and leave checkout alone. Preview it as an administrator, then turn it on for visitors.'),
('Personalize seu site sem editar o tema','Adicione HTML, CSS ou JavaScript só onde precisa. Teste antes de publicar e recupere a versão anterior se algo der errado.',
'O calendário de reservas precisa aparecer no checkout?', 'Um calendário ajuda quem quer agendar uma conversa. Quando o script entra no site inteiro, até quem está finalizando uma compra precisa baixá-lo.',
'Com o OpenSnippets, escolha as páginas que precisam do calendário e deixe o checkout de fora. Confira como administrador antes de mostrar o resultado aos visitantes.')],
'speed':[
('Make your site faster','Someone taps “Get a quote” on a phone. If the page takes too long, they may never reach your form. OpenSpeed helps the useful part of the page appear sooner.',
'Start with a page that pays the bills.','Pick a product page, booking form or services page. Try it on your phone before you change anything. How long until you can read the price or press the button?',
'OpenSpeed can put off loading images below the fold and delay scripts that compete with the first screen. After each change, submit the form or complete a test checkout. A faster page with a broken button costs you the same customer.'),
('Deixe seu site mais rápido','Quem toca em “Pedir orçamento” no celular pode desistir antes de o formulário abrir. O OpenSpeed ajuda a carregar primeiro o que a pessoa precisa ver.',
'Comece pela página que paga as contas.','Escolha uma página de serviço, um produto ou um formulário de reserva. Abra no celular antes de mudar qualquer coisa. Quanto tempo leva até conseguir ler o preço ou tocar no botão?',
'O OpenSpeed pode adiar imagens fora da tela e scripts que disputam espaço com o conteúdo inicial. Depois de cada mudança, envie o formulário ou faça uma compra de teste. Um botão quebrado também custa um cliente.')],
'sentinel':[
('Make your site safer','A stolen password can give someone the keys to your site. OpenSentinel adds a second check at login and helps you spot changes you didn’t make.',
'Would you notice a new administrator?','Imagine opening WordPress on Monday and finding an administrator you never added. Was it a colleague, an update or someone using a stolen account?',
'OpenSentinel checks a second factor at sign-in and watches for changes to files and the database. It gives you evidence to investigate. Keep independent backups and test how to get back in if you lose your phone.'),
('Deixe seu site mais seguro','Uma senha roubada pode entregar o controle do site a outra pessoa. O OpenSentinel exige uma segunda confirmação e ajuda a detectar mudanças que você não fez.',
'Você perceberia um administrador novo?','Imagine abrir o WordPress na segunda-feira e encontrar uma conta de administrador que você nunca criou. Foi alguém da equipe, uma atualização ou um acesso indevido?',
'O OpenSentinel verifica um segundo fator no login e acompanha alterações nos arquivos e no banco. Esses registros ajudam a investigar o que mudou. Mantenha backups independentes e teste como voltar a entrar se perder o celular.')],
'seo':[
('Get found on Google','You rewrote a page, but Google still sends visitors to an old link. OpenSEO helps fix broken paths and shows which searches bring people to your site.',
'What happens after someone clicks?','A customer searches for a service in your neighborhood. The result shows your old business name. The link opens a page that no longer exists. Both problems can outlive a redesign.',
'Use OpenSEO to update page titles and business details, point old addresses to the right pages and check your sitemap. Connect Search Console to see which queries lead to clicks. Search engines decide what to display.'),
('Seja encontrado no Google','Você mudou uma página, mas o Google ainda manda visitantes para o link antigo. O OpenSEO ajuda a corrigir o caminho e mostra quais buscas trazem pessoas ao site.',
'O que acontece depois do clique?','Um cliente procura seu serviço no bairro. O resultado mostra o nome antigo da empresa. O link abre uma página que deixou de existir. Os dois problemas podem continuar mesmo depois de uma reforma no site.',
'Com o OpenSEO você atualiza títulos e dados da empresa, redireciona endereços antigos e confere o sitemap. Conecte o Search Console para descobrir quais pesquisas geram cliques. O buscador decide o que exibir.')]
}
story = [
('Why we build free plugins',
'When a small business pays for a faster website, the real goal is usually simpler. A customer should be able to book an appointment on the bus, with one hand and a weak signal.',
'Now imagine the card on file expires. The site still loads, so nobody notices the plugin has stopped receiving updates. A few months later, a security fix comes out. On some plans, downloading that fix means paying for another year.',
'The awkward part is that the code is still running. It still handles requests, writes files and has access to WordPress. Only the updates went away.',
'That’s why we publish the source and the releases together. You can read the changes, download a fix or ask another developer to maintain a fork. There’s no license key to renew. You still need to back up your site, test updates and install them.'),
('Por que fazemos plugins gratuitos',
'Quando uma pequena empresa paga para ter um site mais rápido, o objetivo costuma ser bem simples. Um cliente precisa conseguir marcar um horário no ônibus, com uma mão só e o sinal ruim.',
'Agora imagine que o cartão cadastrado venceu. O site continua abrindo, então ninguém percebe que as atualizações do plugin pararam. Meses depois, sai uma correção de segurança. Em alguns planos, para baixar a correção é preciso pagar mais um ano.',
'O detalhe incômodo é que o código continua rodando. Continua recebendo requisições, gravando arquivos e acessando o WordPress. Só as atualizações pararam.',
'É por isso que publicamos o código e as versões juntos. Você pode ler as mudanças, baixar uma correção ou pedir a outro desenvolvedor que mantenha uma cópia. Não há licença para renovar. Fazer backup, testar e instalar as atualizações continua sendo importante.')]
def build(pt):
    def t(a,b):return b if pt else a
    home=t('','pt-br/')
    lang=t('en','pt-BR')
    logo=(OUT/'assets/plug.svg').read_text('utf8')
    def page(path,title,description,content,kind,extra=None):
        here=home+path
        root='../'*here.count('/') or './'
        local=root+home
        url=BASE+here
        pages.append(url)
        alt=root+t('pt-br/','')+path
        links=''.join(f'<link rel="alternate" hreflang="{code}" href="{BASE}{pre}{path}">' for code,pre in [('en',''),('pt-BR','pt-br/'),('x-default','')])
        schema={'@context':'https://schema.org','@type':kind,'url':url,'name':title,'description':description,'inLanguage':lang,**(extra or {})}
        label=t('Dark mode','Modo escuro')
        out=OUT/here
        out.mkdir(exist_ok=True,parents=True)
        (out/'index.html').write_text(f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | WPOpenPlugins</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{url}">{links}
<link rel="icon" href="{root}assets/plug.svg"><link rel="stylesheet" href="{root}assets/min.css">
<meta property="og:title" content="{html.escape(title)} | WPOpenPlugins"><meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="{'article' if kind=='Article' else 'website'}">
<meta property="og:image" content="{BASE}assets/social.png">
<script type="application/ld+json">{json.dumps(schema)}</script></head>
<body><header><label title="{label}" class="plug"><input type="checkbox" role="switch" aria-label="{label}">{logo}</label>
<a href="{local}index.html" class="brand">WP<b>Open</b>Plugins</a>
<nav><a href="{local}index.html#plugins">Plugins</a><a href="{local}index.html#guides">{t('Guides','Guias')}</a><a hreflang="{t('pt-BR','en')}" href="{alt}index.html">{t('PT-BR','EN')}</a><a href="{REPO}">GitHub ↗</a></nav></header>
<main>{content.replace('HOME/',local)}</main>
<footer><a href="{GH.rstrip('/')}">@gaetaniarthur</a><a href="{REPO}/blob/main/CONTRIBUTING.md">{t('Contribute','Contribuir')}</a><a href="{REPO}/blob/main/SECURITY.md">{t('Security','Segurança')}</a></footer>
</body></html>''','utf8')
    rows=articles=''
    listing=[]
    for i,key in enumerate(['speed','sentinel','seo','snippets'],1):
        p=plugins[key]
        name='WP Open'+p[0]
        repo=GH+'WPOpen'+p[0]
        claim,desc,hook,problem,answer=copy[key][pt]
        desc += t(' Compatible with Redis Object Cache and Elementor.', ' Compatível com Redis Object Cache e Elementor.')
        plugin='plugins/'+key+'/'
        g=guides[key]
        guide='guides/'+g[0]+'/'
        heading=g[1+pt]
        listing.append({'@type':'ListItem','position':i,'url':BASE+home+plugin,'name':name})
        rows+=f'<section class="row"><h3><a href="{plugin}index.html">{name}</a></h3><div><strong>{claim}</strong><p>{desc}</p></div></section>'
        articles+=f'<li><a href="{guide}index.html">{heading}</a></li>'
        back=f'<a class="back" href="HOME/index.html#plugins">← Plugins</a>'
        action=t('Deployment guide','Como instalar no servidor') if key=='sentinel' else t('Download ZIP','Baixar ZIP')
        page(plugin,name+' — '+claim,desc,f'''<article>{back}<h1>{name}</h1><p class="lead">{desc}</p>
<h2>{hook}</h2><p>{problem}</p><p>{answer}</p>
<h2>{t('Installation','Instalação')}</h2><p>{p[6+pt]}</p>
<p><a href="{repo+p[8]}">{action} ↗</a> · <a href="{repo}">GitHub ↗</a></p>
<h2>{t('Further reading','Leitura recomendada')}</h2><a href="HOME/{guide}index.html">{heading}</a></article>''','WebPage',
        {'mainEntity':{'@type':'SoftwareApplication','name':name,'applicationCategory':'WordPress plugin','operatingSystem':'Linux' if key=='sentinel' else 'Cross-platform','url':repo,'offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}}})
        text=''.join(f'<h2>{r[2*pt]}</h2><p>{r[1+2*pt]}</p>' for r in g[3])
        page(guide,heading,g[3][0][1+2*pt],f'<article><a class="back" href="HOME/index.html#guides">← {t("Guides","Guias")}</a><h1>{heading}</h1>{text}<p><a href="HOME/{plugin}index.html">{name} →</a></p></article>','Article',{'headline':heading,'author':{'@type':'Person','name':'gaetaniarthur','url':GH.rstrip('/')}})
    intro=t('Free, open-source WordPress plugins for performance, security, SEO and code snippets. No annual fees.','Plugins gratuitos e de código aberto para WordPress. Desempenho, segurança, SEO e trechos de código sem anuidade.')
    title=t('Free WordPress plugins','Plugins gratuitos para WordPress')
    prose=''.join(f'<p>{s}</p>' for s in story[pt][1:])
    page('',title+t(' for speed, security and SEO',' de desempenho, segurança e SEO'),intro,f'''
<div class="intro"><h1>{t('Make your site faster, safer and easier to find','Deixe seu site mais rápido, seguro e fácil de encontrar')}<span>.</span></h1><p class="lead">{intro}</p></div>
<section id="plugins"><h2>Plugins</h2>{rows}</section>
<article class="story"><h2>{story[pt][0]}</h2>{prose}</article>
<section id="guides"><h2>{t('WordPress guides','Guias de WordPress')}</h2><ul>{articles}</ul></section>
<p class="note">{t('What keeps breaking on your site?','O que vive dando problema no seu site?')} <a href="{REPO}/issues/new">{t('Suggest a plugin','Sugira um plugin')} ↗</a></p>
''','CollectionPage',{'mainEntity':{'@type':'ItemList','itemListElement':listing}})

if __name__=='__main__':
    build(False)
    build(True)
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in pages)+'</urlset>\n','utf8')
