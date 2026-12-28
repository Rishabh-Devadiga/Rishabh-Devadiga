from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from random import Random
from urllib.request import urlopen


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.target = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-date' in a and 'data-level' in a:
            self.dates[a['id']] = date.fromisoformat(a['data-date'])
        if tag == 'tool-tip':
            self.target = a.get('for')

    def handle_data(self, text):
        if self.target and ' contribution' in text:
            value = text.split()[0].replace(',', '')
            self.counts[self.target] = 0 if value == 'No' else int(value)

    def handle_endtag(self, tag):
        if tag == 'tool-tip':
            self.target = None


def draw(html):
    parser = Calendar()
    parser.feed(html)
    days = {d: parser.counts[k] for k, d in parser.dates.items()}
    end = max(days)
    months = [end.replace(day=1)]
    for _ in range(11):
        months.insert(0, (months[0] - timedelta(days=1)).replace(day=1))
    totals = []
    for a, b in zip(months, months[1:] + [end + timedelta(days=1)]):
        totals.append(sum(days[a + timedelta(days=i)] for i in range((b-a).days)))
    peak = max(totals)
    step = max(1, (peak + 3)//4)
    points = [(85 + 78*i, 347 - n*46/step) for i,n in enumerate(totals)]
    path = 'M' + ' L'.join(f'{x} {y:.2f}' for x,y in points)
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="418" viewBox="0 0 1000 418" fill="#fff1db" font-family="Menlo,Consolas,Liberation Mono,monospace">
<title>Monthly GitHub contributions through {end:%d %B %Y}</title>
<desc>{', '.join(f'{m:%B} {n}' for m,n in zip(months,totals))}</desc>
<defs>
<linearGradient id="copper" x2=".18" y2="1"><stop stop-color="#f4b080"/><stop offset="1" stop-color="#b5684e"/></linearGradient>
<linearGradient id="ivory" x2=".18" y2="1"><stop stop-color="#fff3ce"/><stop offset="1" stop-color="#eea66b"/></linearGradient>
<radialGradient id="sky" cx=".83" cy=".15" r=".82"><stop stop-color="#070911"/><stop offset=".55" stop-color="#10182c"/><stop offset="1" stop-color="#091327"/></radialGradient>
<linearGradient id="area" x2="0" y2="1"><stop stop-color="#59f1db" stop-opacity=".42"/><stop offset="1" stop-color="#49b1ff" stop-opacity=".04"/></linearGradient>
</defs>
<style>@media(prefers-reduced-motion:no-preference){{
@keyframes glint{{50%{{opacity:.15}}}}.star{{animation:glint 4s ease-in-out infinite}}
@keyframes drift{{50%{{transform:translateY(-6px)}}}}.float{{animation:drift 7s ease-in-out infinite}}
@keyframes pulse{{0%{{r:7px;opacity:.9}}100%{{r:19px;opacity:0}}}}.halo{{animation:pulse 3s ease-out infinite}}
}}</style>
<rect width="1000" height="418" rx="22" fill="url(#sky)"/>'''
    rng = Random(42)
    for i in range(95):
        x,y = rng.randrange(25,975),rng.randrange(15,332)
        if x<620 and y<125:
            continue
        s += f'<circle class="star" cx="{x}" cy="{y}" r="{rng.choice([.6,.9,1.3])}" fill="#94a7de" style="animation-delay:-{i%17*.23:.2f}s"/>'
    from space import scene,hole
    s+=hole
    s+=f'''
<text x="42" y="61" font-family="Georgia,Times New Roman,serif" font-size="32" letter-spacing="4">MONTHLY CONTRIBUTIONS</text>
<text x="44" y="101" font-size="22" fill="#ffc292">{sum(totals):,} total</text>
<text x="226" y="101" font-size="19" fill="#d6d1ce">{months[0]:%d %b %Y} – {end:%d %b %Y}</text>'''
    import json
    bars = []
    data = []
    for i,(m,n) in enumerate(zip(months,totals)):
        x = 74+77*i
        y = 337 - 173*n/max(1,peak)
        gold = n == peak and n>0
        top,front,side = ('#fff8de','url(#ivory)','#b67349') if gold else ('#ffd5af','url(#copper)','#7e463b')
        bars.append(f'''<g>
        <path fill="{front}" d="M{x-26} 337V{y}h40V337Z"/>
        <path fill="{side}" d="M{x+14} 337V{y}l12 -9V328Z"/>
        <path fill="{top}" d="M{x-26} {y}l12 -9h40l-12 9Z"/>
        <text x="{x}" y="394" fill="{top}" font-size="22" font-weight="bold" text-anchor="middle">{n}</text>
        <text x="{x}" y="369" font-size="17" letter-spacing="2" fill="#d4c6bc" text-anchor="middle">{m.strftime("%b").upper()}</text></g>''')
        data.append([m.strftime('%b'),m.strftime('%B %Y'),n])
    bars.insert(0,'<path d="M23 347L77 305H981L927 347Z" fill="#2d2b36" stroke="#65534d"/>')
    svg=s+'<g id="chart">'+''.join(bars)+'</g>'+scene(totals)+'</svg>'
    Path('contributions.svg').write_text(svg)
    template=Path('.github/viewer.html').read_text()
    Path('contributions.html').write_text(template.replace('CHART_SVG',svg).replace('MONTH_DATA',json.dumps(data)))

if __name__ == '__main__':
    with urlopen('https://github.com/users/Rishabh-Devadiga/contributions',timeout=30) as response:
        draw(response.read().decode())
