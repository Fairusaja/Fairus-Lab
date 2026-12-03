"""Ilustrasi hero: tabung cahaya, tumpukan kartu isometrik berlambang matematika, awan, dan panel grafik (SVG)."""


def _slab(cx, cy, w, h, sym=None, uid="a"):
    """Satu lempeng isometrik. cx, cy = titik tengah sisi atas, w = lebar, h = tebal."""
    hw = w / 2
    v = hw * 0.577
    top = f"M{cx:.1f},{cy - v:.1f} L{cx + hw:.1f},{cy:.1f} L{cx:.1f},{cy + v:.1f} L{cx - hw:.1f},{cy:.1f} Z"
    left = f"M{cx - hw:.1f},{cy:.1f} L{cx:.1f},{cy + v:.1f} L{cx:.1f},{cy + v + h:.1f} L{cx - hw:.1f},{cy + h:.1f} Z"
    right = f"M{cx + hw:.1f},{cy:.1f} L{cx:.1f},{cy + v:.1f} L{cx:.1f},{cy + v + h:.1f} L{cx + hw:.1f},{cy + h:.1f} Z"
    out = (f'<path d="{left}" fill="url(#gL)"/><path d="{right}" fill="url(#gR)"/><path d="{top}" fill="url(#gT)"/>'
           f'<path d="{top}" fill="none" stroke="#C4B5FD" stroke-opacity=".55" stroke-width="1"/>')
    y0 = cy + v * 0.25 + h * 0.5
    out += (f'<path d="M{cx - hw * 0.82:.1f},{y0:.1f} L{cx - hw * 0.42:.1f},{y0 + v * 0.4:.1f}" stroke="#67E8F9" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M{cx - hw * 0.82:.1f},{y0 + h * 0.4:.1f} L{cx - hw * 0.55:.1f},{y0 + h * 0.4 + v * 0.27:.1f}" stroke="#67E8F9" stroke-opacity=".6" stroke-width="2.2" stroke-linecap="round"/>')
    if sym:
        pw = hw * 0.62
        pv = pw * 0.577
        plate = f"M{cx:.1f},{cy - pv:.1f} L{cx + pw:.1f},{cy:.1f} L{cx:.1f},{cy + pv:.1f} L{cx - pw:.1f},{cy:.1f} Z"
        out += (f'<path d="{plate}" fill="#22D3EE" fill-opacity=".92" filter="url(#glow)"/>'
                f'<text transform="translate({cx:.1f} {cy + 1:.1f}) matrix(.866 .5 -.866 .5 0 0)" text-anchor="middle" '
                f'dominant-baseline="central" font-size="{w * 0.30:.0f}" font-weight="800" fill="#0B1240" '
                f'font-family="Sora,Gabarito,sans-serif">{sym}</text>')
    return out


def _stack(cx, cy, w, syms, cls):
    parts = []
    for k, sym in enumerate(syms):
        parts.append(_slab(cx, cy - k * 30, w, 17, sym if k == len(syms) - 1 else None))
    return f'<g class="art-f {cls}">{"".join(parts[::1])}</g>'


def hero_svg():
    stacks = (_stack(388, 214, 98, ["", "", "π"], "f1")
              + _stack(486, 128, 90, ["", "", "∫"], "f3")
              + _stack(476, 332, 104, ["", "", "∑"], "f2"))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" class="tw" style="animation-delay:{d}s"/>'
                   for x, y, r, c, d in [(70, 70, 2.2, "#67E8F9", 0), (130, 150, 1.6, "#A78BFA", .6), (520, 70, 2, "#67E8F9", 1.2),
                                          (40, 300, 1.8, "#F0ABFC", .3), (330, 40, 1.6, "#67E8F9", 1.8), (540, 260, 1.8, "#A78BFA", .9),
                                          (300, 440, 2, "#67E8F9", 1.5), (90, 420, 1.6, "#F0ABFC", 2.1), (500, 420, 2.2, "#67E8F9", .4)])
    return f'''<svg viewBox="0 0 580 500" role="img" aria-label="Ilustrasi tumpukan kartu tool dengan lambang matematika dan tabung cahaya" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="gT" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7DD3FC"/><stop offset="1" stop-color="#A78BFA"/></linearGradient>
<linearGradient id="gL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B21B6"/><stop offset="1" stop-color="#312E81"/></linearGradient>
<linearGradient id="gR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4F46E5"/><stop offset="1" stop-color="#3730A3"/></linearGradient>
<linearGradient id="gTube" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8B5CF6"/><stop offset=".45" stop-color="#4F46E5"/><stop offset=".78" stop-color="#22D3EE"/><stop offset="1" stop-color="#34D399"/></linearGradient>
<linearGradient id="gCloud" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#67E8F9"/><stop offset="1" stop-color="#38BDF8"/></linearGradient>
<linearGradient id="gBar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDBA74"/><stop offset="1" stop-color="#F97316"/></linearGradient>
<linearGradient id="gPanel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6366F1" stop-opacity=".55"/><stop offset="1" stop-color="#1E1B4B" stop-opacity=".55"/></linearGradient>
<radialGradient id="gBase" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#7C3AED"/><stop offset="1" stop-color="#4C1D95"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
{dots}
<g stroke="#67E8F9" stroke-opacity=".6" stroke-width="1.5" fill="none" stroke-linecap="round">
<path d="M268 392 H340 L372 360 M372 360 H452 M452 360 L498 322"/><path d="M300 330 L352 296 M352 296 H392 L430 262"/>
<path d="M330 230 H372 M470 190 L500 168"/></g>
<g fill="#0B1240" stroke="#67E8F9" stroke-width="1.6"><circle cx="340" cy="392" r="6"/><circle cx="452" cy="360" r="6"/><circle cx="352" cy="296" r="6"/><circle cx="372" cy="230" r="6"/></g>
<ellipse cx="205" cy="396" rx="118" ry="30" fill="#0B1240" opacity=".5"/>
<ellipse cx="205" cy="366" rx="104" ry="28" fill="url(#gBase)"/>
<ellipse cx="205" cy="360" rx="104" ry="28" fill="none" stroke="#C4B5FD" stroke-opacity=".6" stroke-width="1.4"/>
<g class="art-f f2">
<rect x="145" y="70" width="120" height="270" fill="url(#gTube)" opacity=".96"/>
<ellipse cx="205" cy="340" rx="60" ry="15" fill="#34D399"/>
<ellipse cx="205" cy="70" rx="60" ry="15" fill="#A78BFA"/>
<ellipse cx="205" cy="70" rx="60" ry="15" fill="none" stroke="#fff" stroke-opacity=".5"/>
<rect x="152" y="80" width="10" height="250" rx="5" fill="#fff" opacity=".16"/>
<circle cx="190" cy="140" r="9" fill="#FDBA74"/><circle cx="238" cy="178" r="6" fill="#FDE68A"/><circle cx="170" cy="200" r="7" fill="#FDE68A" opacity=".8"/><circle cx="214" cy="290" r="11" fill="#6EE7B7"/></g>
{stacks}
<g class="art-f f3" filter="url(#glow)">
<ellipse cx="170" cy="446" rx="86" ry="14" fill="#0B1240" opacity=".45"/>
<circle cx="132" cy="418" r="30" fill="url(#gCloud)"/><circle cx="178" cy="404" r="40" fill="url(#gCloud)"/><circle cx="222" cy="422" r="28" fill="url(#gCloud)"/>
<rect x="120" y="420" width="120" height="30" rx="15" fill="url(#gCloud)"/><ellipse cx="170" cy="396" rx="26" ry="9" fill="#fff" opacity=".28"/></g>
<g class="art-f f1" transform="translate(28 232)"><g transform="skewY(-10)">
<rect x="0" y="0" width="118" height="84" rx="10" fill="url(#gPanel)" stroke="#67E8F9" stroke-opacity=".7"/>
<rect x="16" y="46" width="11" height="26" rx="3" fill="url(#gBar)"/><rect x="36" y="30" width="11" height="42" rx="3" fill="#67E8F9"/>
<rect x="56" y="38" width="11" height="34" rx="3" fill="url(#gBar)"/><rect x="76" y="20" width="11" height="52" rx="3" fill="#A78BFA"/>
<path d="M14 40 L40 26 L62 34 L96 12" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="2" stroke-linecap="round"/></g></g>
</svg>'''
