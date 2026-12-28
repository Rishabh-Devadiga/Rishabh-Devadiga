def scene(totals):
    frames=[]
    coords=[]
    for i,n in enumerate(totals):
        coords.extend([f'--x{i}:{74+77*i}px',f'--y{i}:{332.5-173*n/max(1,max(totals)):.2f}px'])
        def pos(t,x,y):
            frames.append(f'{100*(i+t)/12:.4f}%{{transform:translate(calc({x}),calc({y}))}}')
        pos(0,f'var(--x{i}) - 12px',f'var(--y{i})')
        pos(.52,f'var(--x{i}) + 12px',f'var(--y{i})')
        if i==11:
            pos(1,'var(--x11) + 12px','var(--y11)')
            break
        for j in range(1,12):
            u=j/12
            x=f'(var(--x{i}) + 12px) * {1-u} + (var(--x{i+1}) - 12px) * {u}'
            y=f'var(--y{i}) * {1-u} + var(--y{i+1}) * {u} - {4*u*(1-u)*(26+abs(totals[i+1]-n)*90/max(1,max(totals))):.2f}px'
            pos(.52+.48*u,x,y)
    return '''<style>
    #walker{pointer-events:none;transform:translate(var(--x0),var(--y0))}
    @media(prefers-reduced-motion:no-preference){
    @keyframes traverse{'''+''.join(frames)+'''}
    @keyframes fade{0%,100%{opacity:0}2%,96%{opacity:1}}
    @keyframes stepA{0%,52%,100%{transform:rotate(0)}13%,39%{transform:rotate(24deg)}26%{transform:rotate(-18deg)}75%{transform:rotate(38deg)}}
    @keyframes stepB{0%,52%,100%{transform:rotate(0)}13%,39%{transform:rotate(-23deg)}26%{transform:rotate(19deg)}75%{transform:rotate(-34deg)}}
    @keyframes core{0%,52%,100%{transform:rotate(0)}15%,40%{transform:rotate(7deg)}28%{transform:rotate(-8deg)}76%{transform:rotate(15deg)}}
    @keyframes flow{to{stroke-dashoffset:-160}}
    #walker{animation:traverse 19.2s linear infinite,fade 19.2s linear infinite}
    .left,.right,.core{animation:stepA 1.6s ease-in-out infinite}
    .right{animation-name:stepB}.core{animation-name:core}
    .stream{animation:flow 4s linear infinite}
    }
    </style>
    <defs>
    <linearGradient id="steel" x2=".23" y2="1"><stop stop-color="#ece2cf"/><stop offset=".25" stop-color="#7e868b"/><stop offset=".57" stop-color="#a4acac"/><stop offset="1" stop-color="#444e59"/></linearGradient>
    <g id="slab" stroke="#171d26" stroke-width=".55">
    <path d="M-4 -26L-7 -28V24L-4 26Z" fill="#28313a"/>
    <path d="M-7 -28H1L4 -26H-4Z" fill="#e3e5e1"/>
    <rect x="-4" y="-26" width="8" height="52" fill="url(#steel)"/>
    <path d="M-4 -21H4M-4 -16H4M-4 -11H4M-4 13H4M-4 19H4M-4 23H4M0 -11V13" opacity=".8"/>
    <path d="M3.4 -25V25" stroke="#ffdfac" opacity=".64"/></g></defs>
    <g id="walker" style="'''+ ';'.join(coords)+'''"><title>TARS</title>
    <g transform="translate(0 -26)">
    <g transform="translate(11 0)"><g class="right"><use href="#slab"/></g></g>
    <g class="core">
    <use href="#slab" x="4"/><use href="#slab" x="-4"/>
    <path fill="#11151b" d="M-8 -16H8V-6H-8ZM-8 13H8V18H-8Z"/>
    <path stroke="#86d3ff" stroke-width=".6" d="M-7 -14H-2M-7 -12H-4M-3 -12H0M-7 -10H-1M3 -13H7"/>
    <text transform="translate(-2 11) rotate(-90)" fill="#ffbe57" font-size="6" font-weight="bold">TARS</text>
    <path stroke="#ffbc5c" stroke-dasharray="1 2" stroke-width="1.5" d="M1 10V-4"/>
    </g>
    <g transform="translate(-12 0)"><g class="left"><use href="#slab"/></g></g>
    </g></g>'''

def make_hole():
    from random import Random
    rng=Random(88)
    s=['''<defs>
    <radialGradient id="aura"><stop stop-color="#fffcdf"/><stop offset=".34" stop-color="#ffcd9c" stop-opacity=".62"/><stop offset=".64" stop-color="#f08c6a" stop-opacity=".16"/><stop offset="1" stop-color="#b14f34" stop-opacity="0"/></radialGradient>
    <radialGradient id="shadow" cx=".8" cy=".2" r=".86"><stop stop-color="#1c1d24"/><stop offset="1" stop-color="#020305"/></radialGradient>
    <linearGradient id="fire"><stop stop-color="#bd552c" stop-opacity="0"/><stop offset=".18" stop-color="#e88d66"/><stop offset=".36" stop-color="#ffe1bb"/><stop offset=".62" stop-color="#fffbe4"/><stop offset=".82" stop-color="#ffbd99"/><stop offset="1" stop-color="#d86a58" stop-opacity="0"/></linearGradient>
    <filter id="bloom" x="-50%" y="-150%" width="200%" height="400%"><feGaussianBlur stdDeviation="4"/></filter>
    </defs>
    <g transform="translate(803 79) rotate(-14)">
    <ellipse rx="162" ry="88" fill="url(#aura)"/>
    <circle r="52" fill="url(#shadow)"/>
    <circle r="43" fill="none" stroke="#fff0ce" stroke-width=".8" opacity=".84"/>
    <g fill="none" stroke="url(#fire)">
    <path d="M-184 1Q-73 5 -55 -21C-34 -70 36 -70 55 -21Q73 4 184 0M-182 1Q-70 -1 -46 27C-25 59 25 59 46 27Q70 0 182 1M-185 1H185" stroke-width="14" filter="url(#bloom)"/>''']
    for side in [-1,1,0]:
        for i in range(98):
            k=rng.gauss(0,1)
            h=(56 if side==-1 else 49)+abs(k)*6
            w=h+4
            y=rng.gauss(0,4)
            if side:
                d=f'M-184 {y:.1f} Q-77 0 {-w:.1f} {side*h*.42:.1f} C{-w*.7:.1f} {side*h*1.25:.1f} {w*.7:.1f} {side*h*1.25:.1f} {w:.1f} {side*h*.42:.1f} Q78 0 184 {-y:.1f}'
            else:
                d=f'M-191 {k*10:.1f} Q-38 {k*3+3:.1f} 192 {k*8:.1f}'
            speed=rng.uniform(1.6,6)
            attr=f'class="stream" stroke-dasharray="43 7 6 30 23 51" style="animation-duration:{speed:.2f}s;animation-delay:-{i*.71}s"' if i%3==0 else ''
            s.append(f'<path d="{d}" stroke-width="{rng.uniform(.28,1.25):.2f}" opacity="{.38/(1+abs(k)**2):.2f}" {attr}/>')
    s.append('''</g><ellipse rx="121" ry="8" fill="url(#aura)" opacity=".6"/>
    <circle cx="-106" cy="-21" r="3.6" fill="#060609" stroke="#ecba93" stroke-width=".45"/></g>''')
    return ''.join(s)

hole=make_hole()
