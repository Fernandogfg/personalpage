import sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit

DARK = HexColor("#1f1f33")
TEXT = HexColor("#333333")
GRAY = HexColor("#555555")
BLUE = HexColor("#0a7bc2")
LINE = HexColor("#c9dcea")

W, H = A4
L, R = 42, W - 37
IND = 50  # recuo do conteúdo das seções

CONTENT = {
    "pt": {
        "title": "CV - Fernando Gabriel Flores Gonçalves",
        "name": "Fernando Gabriel Flores Gonçalves",
        "role": "Desenvolvedor Full Stack Júnior",
        "contact1": "Campo Grande, MS  |  (67) 99177-7181  |  fernandofgfg10@gmail.com",
        "contact2": "github.com/Fernandogfg  |  linkedin.com/in/fernandogabriel-dev  |  fernandev.com.br",
        "s_obj": "OBJETIVO",
        "obj": "Desenvolvedor Full Stack Júnior, bacharel em Ciência da Computação, com experiência em projetos reais: um SaaS em testes com os primeiros usuários e um e-commerce já publicado. Vivência internacional no Canadá, inglês fluente e prática em desenvolvimento assistido por IA (Claude Code, MCPs). Busco contribuir com equipes ágeis em todo o ciclo de desenvolvimento de software.",
        "s_skills": "HABILIDADES TÉCNICAS",
        "skills": [
            ("Frontend:", "React 19, TypeScript, JavaScript, HTML5, CSS3, Tailwind CSS, Framer Motion, GSAP"),
            ("Backend:", "Node.js, Java, PHP, SQL, PostgreSQL, Supabase, Firebase, Redis, Cloudflare Workers"),
            ("Mobile:", "Capacitor (Android), PWA"),
            ("Ferramentas:", "Git/GitHub, VS Code, Vite, Claude Code, Codex, ChatGPT, Gemini, MCPs, Playwright, Figma, Cloudflare Pages"),
        ],
        "s_exp": "EXPERIÊNCIA",
        "exp": [
            ("Desenvolvedor Full Stack – Harmonify", "Fev 2026 – atual", "React 19, TS, Supabase, Node.js, Redis, PHP, Capacitor, Tailwind",
             "SaaS de gestão para clínicas de estética, saúde e bem-estar, em testes com os primeiros usuários. Projeto em equipe, com agenda online, anamnese digital, financeiro, estoque e app Android. Desenvolvi os lembretes por WhatsApp (Node.js, fila com BullMQ/Redis) e participei da integração de pagamentos por cartão e PIX com o Mercado Pago, da geração da cobrança à confirmação pela API. Atuo também no front-end, na agenda, na anamnese e no agendamento público.",
             "harmonify.com.br"),
            ("Desenvolvedor Full Stack (freelance) – PicaWood (Guarim Madeiras)", "Abr 2026 – atual", "React 19, TS, Supabase, Tailwind, Playwright",
             "E-commerce para cliente real. Catálogo, filtros e carrinho; painel administrativo com gestão de fontes e temas; três idiomas (PT/EN/ES); testes E2E com Playwright e loja publicada. Modelei o banco em SQL (PostgreSQL/Supabase): 17 tabelas, como produtos, pedidos, pagamentos, cupons e promoções, todas com RLS.",
             "picawood.com.br"),
        ],
        "s_proj": "PROJETOS",
        "projects": [
            ("Ilhas de Coerência", "React 19, TS, Firebase, PWA, Tailwind",
             "App instalável (PWA) para cliente real: agenda semanal de um grupo de terapeutas. Login com Google, permissões por papel validadas no servidor (Firebase) e geração da imagem da agenda para redes sociais. Em fase final antes da publicação.", None),
            ("FernanDev (Portfólio)", "React 19, Vite, Framer Motion, Supabase",
             "Portfólio pessoal bilíngue (PT/EN), com formulário de contato no Supabase e deploy no Cloudflare.", "fernandev.com.br"),
        ],
        "s_edu": "FORMAÇÃO ACADÊMICA",
        "edu": [
            ("Bacharelado em Ciência da Computação (concluído)", "Set 2022 – Set 2026", "Universidade Estácio de Sá"),
            ("Bacharelado em Engenharia Ambiental (incompleto)", "Abr 2017 – Jan 2021", "UFMS – Universidade Federal de Mato Grosso do Sul"),
        ],
        "s_courses": "CURSOS E CERTIFICAÇÕES",
        "courses": [
            ("Front-End Expert – Trilha Dev FullStack (810h)", "Out 2022 – Jul 2023", "Mach1 – Academia de Programadores"),
            ("Business Diploma – Fundamental Level (100h)", "Jan 2017 – Fev 2017", "ISS Language & Career College of BC (LCC) – Vancouver, Canadá",
             "Disciplinas incluíram Banking and Finance, Business Communication e Customer Service."),
            ("Intensive English Certificate – IE7 Advanced (100h)", "Fev 2017", "ISS Language & Career College of BC (LCC) – Vancouver, Canadá"),
            ("Curso de Inglês – Teens Advanced", "Ago 2010 – Dez 2014", "Fisk Centro de Ensino – Campo Grande, MS"),
        ],
        "s_lang": "IDIOMAS",
        "langs": ["Português – Nativo", "Inglês – Fluente (conversação e escrita)"],
    },
    "en": {
        "title": "CV - Fernando Gabriel Flores Gonçalves",
        "name": "Fernando Gabriel Flores Gonçalves",
        "role": "Junior Full Stack Developer",
        "contact1": "Campo Grande, Brazil  |  +55 67 99177-7181  |  fernandofgfg10@gmail.com",
        "contact2": "github.com/Fernandogfg  |  linkedin.com/in/fernandogabriel-dev  |  fernandev.com.br",
        "s_obj": "OBJECTIVE",
        "obj": "Junior Full Stack Developer with a Bachelor's degree in Computer Science and hands-on experience in real projects, including a SaaS in testing with its first users and a published e-commerce store. Studied in Canada, fluent in English, and experienced with AI-assisted development (Claude Code, MCPs). Looking to contribute to agile teams across the full software development lifecycle.",
        "s_skills": "TECHNICAL SKILLS",
        "skills": [
            ("Frontend:", "React 19, TypeScript, JavaScript, HTML5, CSS3, Tailwind CSS, Framer Motion, GSAP"),
            ("Backend:", "Node.js, Java, PHP, SQL, PostgreSQL, Supabase, Firebase, Redis, Cloudflare Workers"),
            ("Mobile:", "Capacitor (Android), PWA"),
            ("Tools:", "Git/GitHub, VS Code, Vite, Claude Code, Codex, ChatGPT, Gemini, MCPs, Playwright, Figma, Cloudflare Pages"),
        ],
        "s_exp": "EXPERIENCE",
        "exp": [
            ("Full Stack Developer – Harmonify", "Feb 2026 – Present", "React 19, TS, Supabase, Node.js, Redis, PHP, Capacitor, Tailwind",
             "SaaS management platform for aesthetics, health, and wellness clinics, in testing with its first users. Team project with online scheduling, digital intake forms, finances, inventory, and an Android app. I built the WhatsApp reminder service (Node.js, BullMQ/Redis queue) and helped integrate card and PIX payments with Mercado Pago, from creating the charge to confirming payment through the API. I also work on the front end, scheduling, intake forms, and public booking.",
             "harmonify.com.br"),
            ("Full Stack Developer (Freelance) – PicaWood (Guarim Madeiras)", "Apr 2026 – Present", "React 19, TS, Supabase, Tailwind, Playwright",
             "E-commerce store for a real client. Catalog, filters, and cart; admin panel with font and theme management; three languages (PT/EN/ES); E2E tests with Playwright; store published. Designed the SQL database (PostgreSQL/Supabase): 17 tables, including products, orders, payments, coupons, and promotions, all with RLS.",
             "picawood.com.br"),
        ],
        "s_proj": "PROJECTS",
        "projects": [
            ("Ilhas de Coerência", "React 19, TS, Firebase, PWA, Tailwind",
             "Installable app (PWA) for a real client: weekly practice schedule for a group of therapists. Google sign-in, role-based permissions enforced server-side (Firebase), and automatic generation of the weekly schedule image for social media. In the final stage before launch.", None),
            ("FernanDev (Portfolio)", "React 19, Vite, Framer Motion, Supabase",
             "Bilingual (PT/EN) personal portfolio with a Supabase contact form, deployed on Cloudflare.", "fernandev.com.br"),
        ],
        "s_edu": "EDUCATION",
        "edu": [
            ("B.S. in Computer Science (completed)", "Sep 2022 – Sep 2026", "Estácio de Sá University"),
            ("B.S. in Environmental Engineering (not completed)", "Apr 2017 – Jan 2021", "UFMS – Federal University of Mato Grosso do Sul"),
        ],
        "s_courses": "COURSES & CERTIFICATIONS",
        "courses": [
            ("Front-End Expert – FullStack Dev Track (810h)", "Oct 2022 – Jul 2023", "Mach1 – Academia de Programadores"),
            ("Business Diploma – Fundamental Level (100h)", "Jan 2017 – Feb 2017", "ISS Language & Career College of BC (LCC) – Vancouver, Canada",
             "Coursework included Banking and Finance, Business Communication, and Customer Service."),
            ("Intensive English Certificate – IE7 Advanced (100h)", "Feb 2017", "ISS Language & Career College of BC (LCC) – Vancouver, Canada"),
            ("English Course – Teens Advanced", "Aug 2010 – Dec 2014", "Fisk Centro de Ensino – Campo Grande, Brazil"),
        ],
        "s_lang": "LANGUAGES",
        "langs": ["Portuguese – Native", "English – Fluent (speaking and writing)"],
    },
}


def build(lang, out):
    d = CONTENT[lang]
    c = canvas.Canvas(out, pagesize=A4)
    c.setTitle(d["title"])
    c.setAuthor("Fernando Gabriel Flores Gonçalves")
    y = H - 52

    c.setFillColor(DARK); c.setFont("Helvetica-Bold", 23)
    c.drawString(L, y, d["name"]); y -= 18
    c.setFillColor(BLUE); c.setFont("Helvetica", 11.5)
    c.drawString(L, y, d["role"]); y -= 17
    def link(x, yy, text, url, font="Helvetica", size=8.2, color=GRAY, right=False):
        w = c.stringWidth(text, font, size)
        if right:
            x -= w
        c.setFillColor(color); c.setFont(font, size); c.drawString(x, yy, text)
        if url:
            c.linkURL(url, (x, yy - 2, x + w, yy + size), relative=0, thickness=0)
        return x + w

    def url_for(part):
        p = part.strip()
        if "@" in p:
            return "mailto:" + p
        if p.startswith(("github.com", "linkedin.com", "fernandev.com.br")):
            return "https://" + p
        digits = "".join(ch for ch in p if ch.isdigit())
        if len(digits) >= 10:
            return "tel:+" + (digits if digits.startswith("55") else "55" + digits)
        return None

    def contact_line(text, yy):
        x = L
        parts = text.split("  |  ")
        for i, part in enumerate(parts):
            x = link(x, yy, part, url_for(part))
            if i < len(parts) - 1:
                x = link(x, yy, "  |  ", None)

    contact_line(d["contact1"], y); y -= 11
    contact_line(d["contact2"], y); y -= 9
    c.setStrokeColor(BLUE); c.setLineWidth(1.6); c.line(L, y, R, y); y -= 15

    def section(title):
        nonlocal y
        y -= 7
        c.setFillColor(BLUE); c.setFont("Helvetica-Bold", 10.5)
        c.drawString(L, y, title)
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(L, y - 3.5, R, y - 3.5)
        y -= 15

    def para(text, x, size=8.6, color=TEXT, lead=11.5):
        nonlocal y
        c.setFillColor(color); c.setFont("Helvetica", size)
        for ln in simpleSplit(text, "Helvetica", size, R - x):
            c.drawString(x, y, ln); y -= lead

    section(d["s_obj"])
    para(d["obj"], IND)


    section(d["s_skills"])
    for label, val in d["skills"]:
        c.setFillColor(DARK); c.setFont("Helvetica-Bold", 8.6); c.drawString(IND, y, label)
        lw = c.stringWidth(label + " ", "Helvetica-Bold", 8.6)
        c.setFillColor(TEXT); c.setFont("Helvetica", 8.6); c.drawString(IND + lw, y, val)
        y -= 13


    section(d["s_exp"])
    for role, date, tech, desc, url in d["exp"]:
        c.setFillColor(DARK); c.setFont("Helvetica-Bold", 8.8); c.drawString(IND, y, role)
        c.setFillColor(GRAY); c.setFont("Helvetica", 8.2); c.drawRightString(R, y, date)
        y -= 11
        c.setFillColor(BLUE); c.setFont("Helvetica", 7.8); c.drawString(IND + 8, y, tech)
        if url:
            link(R, y, url, "https://" + url, size=7.8, color=BLUE, right=True)
        y -= 11
        para(desc, IND + 8, size=8.2, color=GRAY, lead=10.8)
        y -= 2.5

    section(d["s_proj"])
    for name, tech, desc, url in d["projects"]:
        c.setFillColor(DARK); c.setFont("Helvetica-Bold", 8.8); c.drawString(IND, y, name)
        if url:
            x = IND + c.stringWidth(name, "Helvetica-Bold", 8.8)
            x = link(x, y, "  ·  ", None, size=7.8, color=GRAY)
            link(x, y, url, "https://" + url, size=7.8, color=BLUE)
        c.setFillColor(BLUE); c.setFont("Helvetica", 7.8); c.drawRightString(R, y, tech)
        y -= 11
        para(desc, IND + 8, size=8.2, color=GRAY, lead=10.8)
        y -= 1.5

    def dated(items):
        nonlocal y
        for title, date, sub, *extra in items:
            c.setFillColor(DARK); c.setFont("Helvetica-Bold", 8.8); c.drawString(IND, y, title)
            c.setFillColor(GRAY); c.setFont("Helvetica", 8.2); c.drawRightString(R, y, date)
            y -= 11.5
            c.setFont("Helvetica", 8.2); c.drawString(IND, y, sub)
            for line in extra:
                y -= 10.5
                c.setFillColor(TEXT); c.setFont("Helvetica-Oblique", 8.0); c.drawString(IND, y, line)
            y -= 12.5

    section(d["s_edu"]); dated(d["edu"])
    section(d["s_courses"]); dated(d["courses"])

    section(d["s_lang"])
    for item in d["langs"]:
        c.setFillColor(BLUE); c.circle(L + 4, y + 2.6, 1.6, stroke=0, fill=1)
        c.setFillColor(TEXT); c.setFont("Helvetica", 8.6); c.drawString(IND, y, item)
        y -= 12.5

    c.showPage(); c.save()


if __name__ == "__main__":
    outdir = sys.argv[1]
    build("pt", f"{outdir}/CV_Fernando_Gabriel.pdf")
    build("en", f"{outdir}/CV_Fernando_Gabriel_EN.pdf")
    print("ok")
