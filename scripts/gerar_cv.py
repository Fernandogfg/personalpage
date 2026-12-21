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
        "contact2": "github.com/Fernandogfg  |  linkedin.com/in/fernando-gabriel-b219272b2  |  fernandev.com.br",
        "s_obj": "OBJETIVO",
        "obj": "Desenvolvedor Full Stack Júnior com experiência em projetos reais de médio e grande porte, incluindo plataforma SaaS e e-commerce. Experiência internacional, inglês fluente e prática em desenvolvimento assistido por IA (Claude Code, MCPs). Busco contribuir em equipes ágeis no ciclo completo de desenvolvimento de software.",
        "s_skills": "HABILIDADES TÉCNICAS",
        "skills": [
            ("Frontend:", "React 19, TypeScript, JavaScript, HTML5, CSS3, Tailwind CSS, Framer Motion, GSAP"),
            ("Backend:", "Node.js, Java, PHP, Firebase, Supabase, PostgreSQL, Cloudflare Workers"),
            ("Mobile:", "Capacitor (Android), PWA"),
            ("Ferramentas:", "Git/GitHub, VS Code, Vite, Claude Code, MCPs, Playwright, Figma, Cloudflare Pages"),
        ],
        "s_proj": "PROJETOS",
        "projects": [
            ("Harmonify", "React 19, TS, Supabase, Node.js, PHP, Capacitor, Tailwind",
             "SaaS de gestão para clínicas de estética, saúde e bem-estar. Agenda online, anamnese digital, financeiro, estoque, equipe, lembretes por WhatsApp, deploy staging/prod e app Android via Capacitor."),
            ("PicaWood (Guarim Madeiras)", "React 19, TS, Supabase, Tailwind, Playwright",
             "E-commerce para cliente real. Loja com catálogo, filtros, carrinho, admin com gestão de fontes/temas, i18n (PT/EN/ES), testes E2E com Playwright e deploy em produção."),
            ("TimeOut", "TypeScript, React, PWA, Vite",
             "PWA mobile-first para treinos de academia, 100% offline. — timeout-app-gold.vercel.app"),
            ("FernanDev (Portfólio)", "React 19, Vite, Framer Motion, Supabase",
             "Portfólio pessoal com partículas interativas, i18n, Supabase e deploy Cloudflare Pages. — fernandev.com.br"),
        ],
        "s_edu": "FORMAÇÃO ACADÊMICA",
        "edu": [
            ("Bacharelado em Ciência da Computação", "Set 2022 - Set 2026", "Universidade Estácio de Sá"),
            ("Bacharelado em Engenharia Ambiental (incompleto)", "Abr 2017 - Jan 2021", "UFMS - Universidade Federal de Mato Grosso do Sul"),
        ],
        "s_courses": "CURSOS E CERTIFICAÇÕES",
        "courses": [
            ("Front-End Expert - Trilha Dev FullStack", "2022 - 2023", "Mach1 - 810h"),
            ("Diploma de Negócios + Inglês Avançado", "2018", "Lower Canada College - Vancouver, Canadá"),
            ("Inglês Completo (6 anos)", "2010 - 2016", "Fisk Centro de Ensino"),
        ],
        "s_lang": "IDIOMAS",
        "langs": ["Português  -  Nativo", "Inglês  -  Fluente (conversação e escrita)"],
    },
    "en": {
        "title": "CV - Fernando Gabriel Flores Gonçalves",
        "name": "Fernando Gabriel Flores Gonçalves",
        "role": "Junior Full Stack Developer",
        "contact1": "Campo Grande, MS  |  (67) 99177-7181  |  fernandofgfg10@gmail.com",
        "contact2": "github.com/Fernandogfg  |  linkedin.com/in/fernando-gabriel-b219272b2  |  fernandev.com.br",
        "s_obj": "OBJECTIVE",
        "obj": "Junior Full Stack Developer with hands-on experience in real-world mid-to-large scale projects, including SaaS platforms and e-commerce. International experience, fluent English, and practice in AI-assisted development (Claude Code, MCPs). Looking to contribute to agile teams across the full software development lifecycle.",
        "s_skills": "TECHNICAL SKILLS",
        "skills": [
            ("Frontend:", "React 19, TypeScript, JavaScript, HTML5, CSS3, Tailwind CSS, Framer Motion, GSAP"),
            ("Backend:", "Node.js, Java, PHP, Firebase, Supabase, PostgreSQL, Cloudflare Workers"),
            ("Mobile:", "Capacitor (Android), PWA"),
            ("Tools:", "Git/GitHub, VS Code, Vite, Claude Code, MCPs, Playwright, Figma, Cloudflare Pages"),
        ],
        "s_proj": "PROJECTS",
        "projects": [
            ("Harmonify", "React 19, TS, Supabase, Node.js, PHP, Capacitor, Tailwind",
             "SaaS management platform for aesthetics, health and wellness clinics. Online scheduling, digital intake forms, finances, inventory, staff, WhatsApp reminders, staging/prod deploy, and Android app via Capacitor."),
            ("PicaWood (Guarim Madeiras)", "React 19, TS, Supabase, Tailwind, Playwright",
             "E-commerce for a real client. Store with catalog, filters, cart, admin with font/theme management, i18n (PT/EN/ES), E2E tests with Playwright and production deploy."),
            ("TimeOut", "TypeScript, React, PWA, Vite",
             "Mobile-first PWA for gym workouts, 100% offline. — timeout-app-gold.vercel.app"),
            ("FernanDev (Portfolio)", "React 19, Vite, Framer Motion, Supabase",
             "Personal portfolio with interactive particles, i18n, Supabase and Cloudflare Pages deploy. — fernandev.com.br"),
        ],
        "s_edu": "EDUCATION",
        "edu": [
            ("B.S. Computer Science", "Sep 2022 - Sep 2026", "Estácio de Sá University"),
            ("B.S. Environmental Engineering (incomplete)", "Apr 2017 - Jan 2021", "UFMS - Federal University of Mato Grosso do Sul"),
        ],
        "s_courses": "COURSES & CERTIFICATIONS",
        "courses": [
            ("Front-End Expert - FullStack Dev Track", "2022 - 2023", "Mach1 - 810h"),
            ("Business Diploma + Advanced English", "2018", "Lower Canada College - Vancouver, Canada"),
            ("Complete English (6 years)", "2010 - 2016", "Fisk Language School"),
        ],
        "s_lang": "LANGUAGES",
        "langs": ["Portuguese  -  Native", "English  -  Fluent (speaking and writing)"],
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
    c.setFillColor(GRAY); c.setFont("Helvetica", 8.2)
    c.drawString(L, y, d["contact1"]); y -= 11
    c.drawString(L, y, d["contact2"]); y -= 9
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


    section(d["s_proj"])
    for name, tech, desc in d["projects"]:
        c.setFillColor(DARK); c.setFont("Helvetica-Bold", 8.8); c.drawString(IND, y, name)
        c.setFillColor(BLUE); c.setFont("Helvetica", 7.8); c.drawRightString(R, y, tech)
        y -= 11
        para(desc, IND + 8, size=8.2, color=GRAY, lead=10.8)
        y -= 1.5

    def dated(items):
        nonlocal y
        for title, date, sub in items:
            c.setFillColor(DARK); c.setFont("Helvetica-Bold", 8.8); c.drawString(IND, y, title)
            c.setFillColor(GRAY); c.setFont("Helvetica", 8.2); c.drawRightString(R, y, date)
            y -= 11.5
            c.setFont("Helvetica", 8.2); c.drawString(IND, y, sub)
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
