import os,re
from content import *
URL=os.environ.get("SITE_URL") or os.environ.get("RENDER_EXTERNAL_URL","")
os.makedirs("public",exist_ok=True)
CSS=""":root{--n:#14284b;--g:#b48a3c;--w:#f3f4f6}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;font:17px/1.75 system-ui,sans-serif;color:var(--n);min-height:100vh;background:radial-gradient(circle at 10% 15%,#b48a3c40,transparent 32%),radial-gradient(circle at 90% 55%,#14284b1f,transparent 35%),var(--w);background-attachment:fixed}
.glass,nav,.card,.calc,details,footer{background:#f3f4f6cc;border:1px solid #14284b26;backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-radius:20px;box-shadow:0 12px 40px #14284b1a}
nav{position:sticky;top:10px;z-index:9;margin:10px;padding:12px 20px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;background:#14284bf2;color:var(--w)}
a{color:var(--n);text-decoration-color:var(--g);text-decoration-thickness:2px}nav a{color:var(--w);text-decoration:none}nav .logo{font-weight:800;font-size:1.2rem;color:var(--g)}.links{display:flex;gap:4px;flex-wrap:wrap}.links a{padding:6px 10px;border-radius:99px}.links a:hover,.links a[aria-current]{background:var(--g);color:var(--n)}#m,.burger{display:none}
.hero{text-align:center;padding:96px 20px 64px}h1{font-size:clamp(2.1rem,7vw,4rem);line-height:1.1;margin:0 0 20px}h2{margin:56px 0 20px;line-height:1.25}
main{max-width:1040px;margin:auto;padding:32px 20px}.article{padding:clamp(20px,5vw,48px);margin-bottom:24px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:24px}.card{display:block;border-top:5px solid var(--g);padding:28px;color:var(--n);text-decoration:none;transition:transform .2s,border-color .2s}.card:hover,.card:focus{transform:translateY(-6px);border-color:var(--g)}.card i{font-size:2.4rem;font-style:normal}.card b{display:block;font-size:1.3rem;margin:8px 0}
.btn{display:inline-block;background:var(--g);color:var(--n);padding:14px 28px;border-radius:99px;font-weight:700;text-decoration:none;margin:12px 6px}
.article .facts{grid-template-columns:repeat(4,1fr)}.facts b{display:block;border-bottom:3px solid var(--g)}@media(max-width:800px){.article .facts{grid-template-columns:repeat(2,1fr)}}.facts div{padding:18px}.calc,details{padding:20px 24px;margin:14px 0}summary{cursor:pointer;font-weight:700}
input{display:block;width:100%;padding:12px;font:inherit;border:0;border-radius:10px;background:var(--w);color:var(--n);border:2px solid var(--n)}output{font-weight:800;font-size:1.6rem;color:var(--n)}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:520px}td,th{text-align:left;padding:14px;border-bottom:1px solid #14284b26}
footer{color:var(--n);text-align:center;padding:32px 20px;margin:40px 10px 10px}footer a{margin:0 10px}
@media(max-width:1050px){.burger{display:block;cursor:pointer;font-size:1.5rem}.links{display:none;width:100%;flex-direction:column;padding-top:10px}#m:checked~.links{display:flex}#m{display:block;position:absolute;opacity:0}#m:focus-visible+.burger{outline:2px solid var(--g)}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}"""
open("public/style.css","w").write(CSS)
NAV=f'<nav aria-label="Main"><a class="logo" href="index.html">{SITE}</a><input type="checkbox" id="m" aria-label="Menu"><label class="burger" for="m">☰</label><div class="links">'+"".join(f'<a href="{p[0]}.html">{p[1]}</a>' for p in PAGES)+'</div></nav>'
names=[]
def write(name,title,desc,body,hero=""):
    names.append(name)
    can=f'<link rel="canonical" href="{URL}/{"" if name=="index" else name+".html"}">' if URL else ""
    main=body if hero else f'<article class="glass article"><h1>{title}</h1>{body}</article>'
    open(f"public/{name}.html","w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | {SITE}</title><meta name="description" content="{desc}">{can}<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><link rel="stylesheet" href="style.css">{ADSENSE}</head><body>{NAV.replace(chr(34)+name+'.html'+chr(34)+'>', chr(34)+name+'.html'+chr(34)+' aria-current="page">') if name!='index' else NAV}{hero}<main>{main}</main><footer><p><a href="about.html">About</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy</a></p>© 2027 {SITE}. General information, not financial advice.</footer></body></html>')
def card(p): return f'<a class="card" href="{p[0]}.html"><i>{p[2]}</i><b>{p[1]}</b>{p[4]}<br><span style="text-decoration:underline var(--g) 3px">Read the guide</span></a>'
def items(x): return "".join(f"<li>{i}</li>" for i in x)
home='<h2 id="guides">Choose your path</h2><div class="grid">'+"".join(map(card,PAGES))+'</div><h2>Compare before you choose</h2><p>Rough guidance, not a promise of earnings.</p><div class="glass scroll"><table><tr><th>Path</th><th>Start cost</th><th>First pay</th><th>Main risk</th></tr>'+"".join(f'<tr><td><a href="{p[0]}.html">{p[1]}</a></td><td>{e[1]}</td><td>{e[2]}</td><td>{e[3]}</td></tr>' for p in PAGES if (e:=EXTRA.get(p[0])))+'</table></div><h2>Start in three steps</h2><div class="grid facts"><div class="glass"><b>1. Protect your money</b>List your costs and keep some emergency cash before spending on any idea.</div><div class="glass"><b>2. Test one path</b>Give it 30 days and a fixed number of hours each week.</div><div class="glass"><b>3. Judge the result</b>Subtract every cost, divide by your hours, then continue, change or stop.</div></div><h2>Common questions</h2><details><summary>Can I start with no money?</summary>Often yes, with a service or skill. You still spend time and data.</details><details><summary>How fast will I earn?</summary>It varies widely. Some people earn nothing, so do not rely on a new idea for urgent bills.</details><details><summary>How do I spot a scam?</summary>Guaranteed profit, pressure to hurry and fees to withdraw are warning signs.</details>'
write("index","Ways to make money in 2027","Honest guides to side hustles, AI work, content, affiliate marketing, forex, crypto and saving.",home,'<header class="hero"><h1>Earn more. Keep more.</h1><p>Clear money guides for 2027, with costs and risks included.</p><a class="btn" href="#guides">Explore the guides</a><a class="btn" href="students.html">I’m a student</a></header>')
for p in PAGES:
    body=p[5]
    if p[0] in EXTRA:
        best,cost,speed,risk,plan,bad,q,ans=EXTRA[p[0]]
        body=f'<div class="grid facts">'+"".join(f'<div class="glass"><b>{k}</b>{v}</div>' for k,v in [("Best for",best),("Start cost",cost),("First pay",speed),("Main risk",risk)])+f'</div>{body}<h2>Your 7-day plan</h2><ol>{items(plan)}</ol><h2>Mistakes to avoid</h2><ul>{items(bad)}</ul><details><summary>{q}</summary>{ans}</details>'
    more="".join(map(card,[x for x in PAGES if x!=p][:3]))
    write(p[0],p[3],p[4],body+f'<h2>Keep exploring</h2><div class="grid">{more}</div>')
write("about","About","About this site.",f"<p>{SITE} explains ways to earn and save in plain language. [Add who you are.]</p>")
write("contact","Contact","Contact us.",f'<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a></p>')
write("privacy","Privacy policy","How data is used.",f'<p>This site may use Google AdSense. Third-party vendors, including Google, use cookies to serve ads based on prior visits to this and other websites. You can opt out of personalised ads in <a href="https://adssettings.google.com">Ads Settings</a>. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses data</a>.</p><p>Calculator entries stay in your browser. Our host may log technical data such as IP addresses. Contact: {EMAIL}.</p>')
if PUB_ID: open("public/ads.txt","w").write(f"google.com, {PUB_ID}, DIRECT, f08c47fec0942fa0\n")
if URL:
    open("public/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{URL}/{'' if n=='index' else n+'.html'}</loc></url>" for n in names)+"</urlset>")
open("public/robots.txt","w").write("User-agent: *\nAllow: /\n"+(f"Sitemap: {URL}/sitemap.xml\n" if URL else ""))
for n in names:
    for l in re.findall(r'href="([\w-]+\.html)',open(f"public/{n}.html").read()): assert os.path.exists("public/"+l),l
print(len(names),"pages built, internal links OK")
