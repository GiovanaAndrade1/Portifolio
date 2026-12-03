from pathlib import Path
from html import escape
import json,re

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'content/site.json').read_text(encoding='utf-8'))
NAV = [('index.html', 'Home', 'home'), ('sobre.html', 'Sobre mim', 'user'), ('recomendacoes.html', 'Recomendações', 'recommendations'), ('certificados.html', 'Certificados', 'certificate'), ('projetos.html', 'Projetos', 'projects'), ('stack.html', 'Stack', 'stack'), ('contato.html', 'Contato', 'contact')]

def e(value):
    return escape(str(value), quote=True)

def social_link(kind, label, href, prefix=''):
    return f'<a class="social-link" href="{e(href)}" target="_blank" rel="noopener noreferrer"><img class="social-icon" src="{prefix}assets/icons/{kind}.svg" alt="" width="20" height="20"><span>{e(label)}</span></a>'

def button(label, href):
    return f'<a class="button" href="{e(href)}">{e(label)} <span aria-hidden="true">→</span></a>'

def blocks(items):
    result = []
    for item in items:
        tag = item['tag']
        if tag not in ('h1','h2','h3','h4','p'): continue
        if tag == 'h3' or re.match(r'^\d{2}\s[—–]', item['text']): tag = 'h2'
        result.append(f'<{tag}>{e(item["text"])}</{tag}>')
    return '\n'.join(result)

def cards(projects, prefix=''):
    return '<div class="project-grid">' + ''.join(f'''
    <a class="project-card" href="{prefix}projetos/{p['slug']}.html">
      <div class="project-image"><img src="{prefix}assets/images/{p['image']}" alt="{e(p['title'])}" loading="lazy" width="800" height="480"><span class="project-arrow" aria-hidden="true">↗</span></div>
      <div class="project-info"><span class="eyebrow">{e(p['category'])}</span><h3>{e(p['title'])}</h3></div>
    </a>''' for p in projects) + '</div>'

def stack_cards(items, detailed=False):
    return '<div class="stack-grid">' + ''.join(f'''<article class="stack-card"><div class="stack-heading"><span class="tech-icon" aria-hidden="true"><img src="assets/icons/{e(t['icon'])}" alt="" width="44" height="44" loading="lazy"></span><div><h{2 if detailed else 3}>{e(t['name'])}</h{2 if detailed else 3}><span class="muted">{e(t['subtitle'])}</span></div></div>{f'<p>{e(t["description"])}</p>' if detailed else ''}</article>''' for t in items) + '</div>'

def certificate_cards(items):
    cards_html = []
    for item in items:
        base = 'assets/certificados/' + item['slug']
        metadata = ' · '.join(value for value in [item['date'], item['hours']] if value)
        cards_html.append(f'<article class="certificate-card"><a class="certificate-preview" href="{base}.pdf" target="_blank" rel="noopener noreferrer" aria-label="Visualizar certificado: {e(item["title"])}"><img src="{base}.jpg" alt="Prévia do certificado: {e(item["title"])}" loading="lazy" width="1200" height="850"></a><div class="certificate-info"><span class="eyebrow">{e(item["category"])}</span><h2>{e(item["title"])}</h2><p class="certificate-issuer">{e(item["issuer"])}</p><p class="certificate-meta">{e(metadata)}</p><p>{e(item["description"])}</p><div class="certificate-actions"><a href="{base}.pdf" target="_blank" rel="noopener noreferrer">Visualizar PDF <span aria-hidden="true">↗</span></a><a href="{base}.pdf" download>Baixar PDF <span aria-hidden="true">↓</span></a></div></div></article>')
    return '<div class="certificate-grid">' + ''.join(cards_html) + '</div>'

def recommendation_cards(items):
    cards_html = []
    for item in items:
        message = ''.join(f'<p>{e(paragraph)}</p>' for paragraph in item['paragraphs'])
        date = f'<span class="recommendation-date">{e(item["date"])}</span>' if item['date'] else ''
        note = f'<span class="recommendation-note">{e(item.get("excerpt_label", "Trechos da carta original"))}</span>' if item.get('excerpt') else ''
        link = ''
        if item.get('attachment'):
            download = ' download' if item['attachment'].endswith('.docx') else ''
            link = f'<a class="recommendation-document" href="{e(item["attachment"])}" target="_blank" rel="noopener noreferrer"{download}>{e(item["attachment_label"])} <span aria-hidden="true">↗</span></a>'
        cards_html.append(f'<article class="recommendation-card"><div class="recommendation-header"><span class="recommendation-avatar" aria-hidden="true">{e(item["initials"])}</span><div class="recommendation-author"><h2>{e(item["name"])}</h2><p>{e(item["role"])}</p><p>{e(item["organization"])}</p></div><span class="recommendation-category">{e(item["category"])}</span></div><div class="recommendation-message">{message}</div><div class="recommendation-footer">{date}{note}{link}</div></article>')
    return '<div class="recommendations-list">' + ''.join(cards_html) + '</div>'

def page(filename, title, body, active='index.html', prefix=''):
    nav = ''.join(f'<a href="{prefix}{url}" {"aria-current=\"page\"" if active == url else ""}><img class="nav-icon" src="{prefix}assets/icons/{("user-active" if active == url else "user-outline") if icon == "user" else icon}.svg" alt="" width="18" height="18">{label}</a>' for url,label,icon in NAV)
    social = social_link('github', 'GitHub', DATA['github'], prefix) + social_link('gmail', 'E-mail', 'https://mail.google.com/mail/?view=cm&fs=1&to=' + DATA['email'], prefix) + social_link('linkedin', 'LinkedIn', DATA['linkedin'], prefix)
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(DATA['intro'])}">
  <meta name="theme-color" content="#ffffff">
  <title>{e(title)} | {e(DATA['name'])}</title>
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}assets/css/styles.css">
  <script src="{prefix}assets/js/main.js" defer></script>
  <noscript><style>.navigation-panel {{ display: flex; }} .menu-toggle {{ display: none; }}</style></noscript>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
  <div class="site-shell">
    <header class="sidebar">
      <a class="identity" href="{prefix}index.html"><img src="{prefix}assets/images/giovana.jpeg" alt="" width="48" height="48"><span><strong>{e(DATA['name'])}</strong><span>{e(DATA['role'])}</span></span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="navegacao"><span aria-hidden="true">☰</span><span class="sr-only">Abrir menu</span></button>
      <div class="navigation-panel" id="navegacao"><nav aria-label="Navegação principal">{nav}</nav><div class="social-links" aria-label="Redes sociais">{social}</div></div>
    </header>
    <div class="main-column">
      <main id="conteudo">{body}</main>
      <footer><span>© {DATA['name']}. Todos os direitos reservados.</span><div><a href="{prefix}privacidade.html">Privacidade</a><a href="{prefix}cookies.html">Cookies</a></div></footer>
    </div>
  </div>
</body>
</html>'''
    path = ROOT / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding='utf-8')

STATUS = '<span class="availability"><span aria-hidden="true"></span>Available for Work</span>'

def intro(title, description=''):
    return f'<section class="intro">{STATUS}<h1>{e(title)}</h1>{f"<p>{e(description)}</p>" if description else ""}</section>'

def build():
    page('index.html', 'Portfólio', intro('Muito Prazer, me chamo Giovana Andrade...', DATA['intro']) + button('Mais sobre mim','sobre.html') + '<section class="section"><h2>Projetos Recentes</h2>' + cards(DATA['projects'][:3]) + button('Todos os projetos','projetos.html') + '</section><section class="section"><h2>Minha stack</h2>' + stack_cards(DATA['stack'][:3]) + button('Todas stacks','stack.html') + '</section>')
    page('projetos.html','Projetos',intro('Meus Projetos:') + cards(DATA['projects']), 'projetos.html')
    about = DATA['about']
    experiences = '<section class="prose"><h2>Experiências</h2>' + ''.join(f'<article class="experience"><h3>{e(x["title"])}</h3><div class="experience-meta"><span>{e(x["organization"])}</span><span>{e(x["period"])}</span></div><p>{e(x["description"])}</p></article>' for x in DATA['experiences']) + '</section>'
    page('sobre.html','Sobre mim', '<div class="about-hero">' + intro(about[0]['text'],about[1]['text']) + '<img class="about-photo" src="assets/images/giovana.jpeg" alt="Giovana Andrade" width="1200" height="1600"></div>' + '<div class="prose">' + blocks(about[2:]) + '</div>' + experiences + button('Se interessou?','contato.html'),'sobre.html')
    recommendations = intro('Recomendações', 'Mensagens de professores e de quem acompanhou minha trajetória acadêmica e profissional.') + recommendation_cards(DATA.get('recommendations', []))
    page('recomendacoes.html', 'Recomendações', recommendations, 'recomendacoes.html')
    page('certificados.html', 'Certificados', intro('Certificados', 'Cursos, projetos de extensão e reconhecimentos que fazem parte da minha formação.') + certificate_cards(DATA.get('certificates', [])), 'certificados.html')
    page('stack.html','Minha stack',intro('Minhas Skills Stacks:') + stack_cards(DATA['stack'],True),'stack.html')
    contact = intro('Vamos conversar!','Sinta-se à vontade para entrar em contato caso tenha interesse no meu perfil ou alguma oportunidade profissional. Responderei o mais breve possível.') + f'''
    <section class="section contact-section"><h2>Entre em contato</h2>
      <form id="contact-form" data-email="{e(DATA['email'])}">
        <label for="nome">Nome</label><input id="nome" name="nome" autocomplete="name" required maxlength="120" placeholder="Seu nome">
        <label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email" required maxlength="200" placeholder="seu@email.com">
        <label for="mensagem">Mensagem</label><textarea id="mensagem" name="mensagem" rows="6" required maxlength="5000" placeholder="Como podemos trabalhar juntos?"></textarea>
        <p class="form-hint">Abre o Gmail no navegador com a mensagem preenchida. Entre na sua conta, se necessário, revise e clique em Enviar.</p>
        <button class="button" type="submit"><img class="social-icon" src="assets/icons/gmail.svg" alt="" width="20" height="20">Abrir no Gmail</button><p id="form-status" role="status" aria-live="polite"></p>
        <noscript><p>Escreva diretamente para <a href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={e(DATA['email'])}" target="_blank" rel="noopener noreferrer">{e(DATA['email'])}</a>.</p></noscript>
      </form>
    </section><section class="section"><h2>Contato</h2>{social_link("gmail", DATA["email"], "https://mail.google.com/mail/?view=cm&fs=1&to=" + DATA["email"])}<h2 class="social-title">Social</h2><div class="contact-social">{social_link("github", "GitHub", DATA["github"])}{social_link("linkedin", "LinkedIn", DATA["linkedin"])}</div></section>'''
    page('contato.html','Contato',contact,'contato.html')
    for project in DATA['projects']:
        href = project['url']
        cta = f'<a class="button" href="{e(href)}" target="_blank" rel="noopener noreferrer">Visualizar projeto <span aria-hidden="true">↗</span></a>' if href else button('Conversar sobre o projeto','../contato.html')
        if project.get('links'):
            cta = '<div class="project-links">' + ''.join(f'<a class="button" href="{e(link["url"])}" target="_blank" rel="noopener noreferrer">{e(link["label"])} <span aria-hidden="true">↗</span></a>' for link in project['links']) + '</div>'
        body = '<a class="back-link" href="../projetos.html">← Voltar</a>' + f'<section class="intro project-intro"><h1>{e(project["title"])}</h1><span class="eyebrow">{e(project["category"])}</span></section>' + cta + f'<img class="detail-image" src="../assets/images/{project["image"]}" alt="{e(project["title"])}" width="1000" height="600"><article class="prose">{blocks(project["body"])}</article><section class="section"><h2>Outros projetos</h2>' + cards([p for p in DATA['projects'] if p!=project][:2],'../') + '</section>'
        page(f'projetos/{project["slug"]}.html',project['title'],body,'projetos.html','../')
    page('privacidade.html','Privacidade',intro('Privacidade') + '<div class="prose"><p>Este portfólio estático não possui cadastro, ferramentas de análise de acesso ou armazenamento de dados pessoais no navegador.</p><p>O formulário abre o Gmail no navegador com os dados informados na mensagem. O envio só ocorre quando você o confirma no Gmail. O serviço segue a política de privacidade do Google. As informações enviadas por e-mail serão utilizadas para responder ao seu contato.</p><p>Links para plataformas externas seguem as políticas de privacidade dessas plataformas.</p></div>')
    page('cookies.html','Cookies',intro('Cookies') + '<div class="prose"><p>Esta versão estática do portfólio não utiliza cookies, ferramentas de rastreamento ou armazenamento local. As imagens e estilos são carregados da própria pasta do site.</p><p>Ao acessar links externos, consulte a política de cookies do respectivo serviço.</p></div>')
    print(f'{len(DATA["projects"]) + 9} páginas HTML geradas com sucesso.')

if __name__ == '__main__':
    build()
