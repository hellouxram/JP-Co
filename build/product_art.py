"""Brand-styled mock illustrations for the client-work cards (navy, gold, cream). Illustrative only."""
G = "#D4B483"; GD = "#B8935A"; CREAM = "#F8F5EB"; INK = "#0B1F3B"; MUTE = "#C9CED6"; LINE = "#E4E1D6"

def _phone(x, y, w=118, h=236, inner=""):
    return (f'<g transform="translate({x} {y})">'
            f'<rect width="{w}" height="{h}" rx="18" fill="#0A1A33" stroke="{G}" stroke-opacity=".55" stroke-width="1.2"/>'
            f'<rect x="7" y="7" width="{w-14}" height="{h-14}" rx="12" fill="{CREAM}"/>'
            f'<rect x="{w/2-16}" y="11" width="32" height="5" rx="2.5" fill="#0A1A33"/>{inner}</g>')

def _lines(x, y, widths, gap=9, h=4, color=MUTE):
    return "".join(f'<rect x="{x}" y="{y+i*gap}" width="{w}" height="{h}" rx="2" fill="{color}"/>' for i, w in enumerate(widths))

def news_a():
    # Andhrapatham: lead story with image, then a story list
    inner = (f'<rect x="14" y="24" width="38" height="6" rx="3" fill="{INK}"/><circle cx="96" cy="27" r="4" fill="{G}"/>'
             f'<rect x="14" y="38" width="90" height="52" rx="6" fill="{INK}"/>'
             f'<path d="M14 78 L40 58 L58 72 L72 62 L104 86 L104 84 Q104 90 98 90 L20 90 Q14 90 14 84Z" fill="{GD}" fill-opacity=".85"/>'
             f'<circle cx="88" cy="52" r="6" fill="{G}"/>'
             f'<rect x="14" y="97" width="22" height="5" rx="2.5" fill="{G}"/>'
             + _lines(14, 108, [90, 72], 8, 5, INK) +
             "".join(f'<rect x="14" y="{132+i*30}" width="26" height="22" rx="4" fill="{MUTE}"/>' + _lines(46, 135+i*30, [58, 44], 7, 4) for i in range(3)))
    side = (f'<g transform="translate(232 70)"><rect width="128" height="150" rx="10" fill="{CREAM}" fill-opacity=".08" stroke="{G}" stroke-opacity=".35"/>'
            f'<rect x="14" y="16" width="44" height="5" rx="2.5" fill="{G}"/>' + _lines(14, 32, [98, 86, 92, 60], 10, 4, "#8796AD") +
            f'<rect x="14" y="80" width="100" height="56" rx="6" fill="{G}" fill-opacity=".14"/>' + _lines(24, 94, [70, 56, 64], 10, 4, G) + '</g>')
    return _phone(96, 34, inner=inner) + side

def news_b():
    # AP Dandora: breaking-news banner, video card, trending list
    inner = (f'<rect x="7" y="22" width="104" height="18" fill="{GD}"/><rect x="14" y="28" width="40" height="6" rx="3" fill="{CREAM}"/>'
             f'<rect x="60" y="29" width="44" height="4" rx="2" fill="{CREAM}" fill-opacity=".7"/>'
             f'<rect x="14" y="48" width="90" height="58" rx="6" fill="{INK}"/>'
             f'<circle cx="59" cy="77" r="13" fill="{G}"/><path d="M55 70 L66 77 L55 84Z" fill="{INK}"/>'
             f'<rect x="20" y="96" width="50" height="3" rx="1.5" fill="{G}"/>'
             + _lines(14, 114, [84, 66], 8, 5, INK) +
             "".join(f'<text x="14" y="{150+i*24}" font-family="Inter, sans-serif" font-size="11" font-weight="700" fill="{G}">{i+1}</text>' + _lines(28, 142+i*24, [76, 52], 7, 4) for i in range(3)))
    side = (f'<g transform="translate(40 92)"><rect width="104" height="118" rx="10" fill="{CREAM}" fill-opacity=".08" stroke="{G}" stroke-opacity=".35"/>'
            f'<circle cx="22" cy="24" r="9" fill="{G}" fill-opacity=".9"/><path d="M19 20 L27 24 L19 28Z" fill="{INK}"/>'
            + _lines(38, 19, [52, 36], 8, 4, "#8796AD") +
            f'<rect x="12" y="48" width="80" height="4" rx="2" fill="{G}" fill-opacity=".5"/><rect x="12" y="48" width="48" height="4" rx="2" fill="{G}"/>'
            + _lines(12, 66, [80, 70, 76, 54], 10, 4, "#8796AD") + '</g>')
    return side + _phone(214, 34, inner=inner)

def _window(x, y, w, h, inner):
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="10" fill="{CREAM}" stroke="{G}" stroke-opacity=".5"/>'
            f'<rect width="{w}" height="22" rx="10" fill="#E9E4D4"/><rect y="12" width="{w}" height="10" fill="#E9E4D4"/>'
            + "".join(f'<circle cx="{14+i*11}" cy="11" r="3.2" fill="{c}"/>' for i, c in enumerate([GD, MUTE, MUTE])) + inner + '</g>')

def inventory():
    rows = ""
    for i, (w, st) in enumerate([(70, G), (56, "#7FA37F"), (64, G), (48, "#C98B7A"), (60, "#7FA37F")]):
        yy = 112 + i * 20
        rows += (f'<rect x="16" y="{yy}" width="14" height="14" rx="3" fill="{MUTE}"/>'
                 f'<rect x="38" y="{yy+5}" width="{w}" height="4" rx="2" fill="#8796AD"/>'
                 f'<rect x="132" y="{yy+5}" width="24" height="4" rx="2" fill="#8796AD"/>'
                 f'<rect x="176" y="{yy+3}" width="34" height="9" rx="4.5" fill="{st}" fill-opacity=".35"/><rect x="182" y="{yy+6}" width="22" height="3" rx="1.5" fill="{st}"/>')
    kpi = "".join(f'<g transform="translate({16+i*72} 34)"><rect width="64" height="44" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
                  f'<rect x="9" y="10" width="28" height="4" rx="2" fill="{MUTE}"/><rect x="9" y="22" width="{v}" height="10" rx="3" fill="{c}"/></g>'
                  for i, (v, c) in enumerate([(36, INK), (28, GD), (40, INK)]))
    head = f'<rect x="16" y="94" width="196" height="1" fill="{LINE}"/>' + _lines(16, 86, [40], 0, 4, INK)
    win = _window(36, 40, 228, 222, kpi + head + rows)
    bars = "".join(f'<rect x="{18+i*16}" y="{120-h}" width="9" height="{h}" rx="2" fill="{G if i in (3,5) else "#8796AD"}"/>' for i, h in enumerate([34, 52, 40, 70, 46, 84]))
    card = (f'<g transform="translate(250 64)"><rect width="122" height="140" rx="10" fill="#0E2546" stroke="{G}" stroke-opacity=".45"/>'
            f'<rect x="14" y="16" width="52" height="5" rx="2.5" fill="{G}"/><rect x="14" y="28" width="34" height="4" rx="2" fill="#8796AD"/>{bars}'
            f'<rect x="14" y="124" width="94" height="1" fill="{G}" fill-opacity=".4"/></g>')
    return win + card

def hospital():
    slots = ""
    for i, (t, w, c) in enumerate([("09:00", 70, G), ("09:30", 54, "#7FA37F"), ("10:00", 64, G), ("10:30", 46, "#8796AD")]):
        yy = 104 + i * 30
        slots += (f'<text x="16" y="{yy+13}" font-family="Inter, sans-serif" font-size="8" fill="#5B6470">{t}</text>'
                  f'<rect x="48" y="{yy}" width="150" height="22" rx="5" fill="#FFFFFF" stroke="{LINE}"/>'
                  f'<rect x="48" y="{yy}" width="4" height="22" rx="2" fill="{c}"/>'
                  f'<circle cx="66" cy="{yy+11}" r="6" fill="{MUTE}"/><rect x="78" y="{yy+6}" width="{w}" height="4" rx="2" fill="#8796AD"/><rect x="78" y="{yy+13}" width="{w-20}" height="3" rx="1.5" fill="{MUTE}"/>')
    stats = "".join(f'<g transform="translate({16+i*66} 34)"><rect width="58" height="48" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
                    f'<rect x="9" y="10" width="26" height="4" rx="2" fill="{MUTE}"/><text x="9" y="36" font-family="Inter, sans-serif" font-size="14" font-weight="700" fill="{INK}">{n}</text></g>'
                    for i, n in enumerate(["42", "18", "7"]))
    win = _window(30, 40, 216, 230, stats + _lines(16, 92, [60], 0, 4, INK) + slots)
    card = (f'<g transform="translate(240 70)"><rect width="132" height="150" rx="12" fill="#0E2546" stroke="{G}" stroke-opacity=".45"/>'
            f'<circle cx="66" cy="44" r="22" fill="{G}" fill-opacity=".16" stroke="{G}"/>'
            f'<path d="M66 32v24M54 44h24" stroke="{G}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M14 98 h22 l8 -16 l10 30 l8 -20 l6 6 h50" fill="none" stroke="{G}" stroke-width="1.8" stroke-linejoin="round"/>'
            + _lines(14, 122, [86, 64], 9, 4, "#8796AD") + '</g>')
    return win + card


def local_commerce():
    # MeeBuddy: category grid, shop cards, delivery card
    cats = "".join(f'<rect x="{14+(i%4)*24}" y="{58+(i//4)*26}" width="18" height="18" rx="5" fill="{[G, INK, "#7FA37F", GD][i%4]}" fill-opacity="{1 if i<4 else .55}"/>' for i in range(8))
    inner = (f'<rect x="14" y="24" width="50" height="6" rx="3" fill="{INK}"/><circle cx="98" cy="27" r="5" fill="{G}"/>'
             f'<rect x="14" y="38" width="90" height="12" rx="6" fill="#FFFFFF" stroke="{LINE}"/><rect x="22" y="42" width="40" height="4" rx="2" fill="{MUTE}"/>'
             + cats +
             "".join(f'<rect x="14" y="{118+i*36}" width="90" height="30" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
                     f'<rect x="20" y="{123+i*36}" width="20" height="20" rx="4" fill="{MUTE}"/>' + _lines(46, 125+i*36, [44, 30], 7, 4, "#8796AD")
                     + f'<rect x="84" y="{129+i*36}" width="14" height="8" rx="4" fill="{G}"/>' for i in range(3)))
    side = (f'<g transform="translate(36 96)"><rect width="112" height="118" rx="10" fill="{CREAM}" fill-opacity=".08" stroke="{G}" stroke-opacity=".35"/>'
            f'<path d="M30 30 h52 l-6 30 h-40z" fill="none" stroke="{G}" stroke-width="2" stroke-linejoin="round"/><path d="M40 30 q16 -18 32 0" fill="none" stroke="{G}" stroke-width="2"/>'
            f'<circle cx="42" cy="68" r="3" fill="{G}"/><circle cx="70" cy="68" r="3" fill="{G}"/>'
            + _lines(14, 84, [84, 60], 10, 4, "#8796AD") + '</g>')
    return side + _phone(214, 34, inner=inner)

def news_feed():
    # LiveBreak: category tabs, feed cards, bottom nav, vertical video clip
    tabs = "".join(f'<rect x="{14+i*30}" y="38" width="{26 if i else 28}" height="11" rx="5.5" fill="{INK if i==0 else "#FFFFFF"}" stroke="{LINE}"/>' for i in range(3))
    feed = "".join(f'<rect x="14" y="{58+i*52}" width="90" height="46" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
                   f'<rect x="20" y="{64+i*52}" width="30" height="34" rx="4" fill="{[INK, GD][i%2]}"/>' + _lines(56, 66+i*52, [42, 36, 24], 8, 4, "#8796AD") for i in range(3))
    nav = f'<rect x="7" y="208" width="104" height="21" fill="#FFFFFF"/>' + "".join(f'<circle cx="{20+i*20}" cy="218" r="{4 if i!=1 else 5}" fill="{G if i==1 else MUTE}"/>' for i in range(5))
    inner = f'<rect x="14" y="24" width="44" height="6" rx="3" fill="{INK}"/><rect x="92" y="23" width="12" height="8" rx="2" fill="{MUTE}"/>' + tabs + feed + nav
    clip = (f'<g transform="translate(250 58)"><rect width="96" height="168" rx="12" fill="#0E2546" stroke="{G}" stroke-opacity=".5"/>'
            f'<rect x="8" y="8" width="80" height="128" rx="8" fill="#16396A"/><path d="M8 110 L34 86 L52 100 L66 90 L88 108 V128 Q88 136 80 136 H16 Q8 136 8 128Z" fill="{GD}" fill-opacity=".7"/>'
            f'<circle cx="48" cy="58" r="14" fill="{G}"/><path d="M44 51 L56 58 L44 65Z" fill="#0E2546"/>'
            + _lines(10, 146, [58, 40], 8, 4, "#8796AD") + '</g>')
    return _phone(100, 34, inner=inner) + clip

def careers():
    # CareerCova: job listings, profile/resume score, study-abroad badge
    jobs = ""
    for i, (w, tag) in enumerate([(84, G), (70, "#7FA37F"), (90, "#8796AD"), (64, G)]):
        yy = 66 + i * 38
        jobs += (f'<rect x="16" y="{yy}" width="150" height="32" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
                 f'<rect x="24" y="{yy+7}" width="18" height="18" rx="4" fill="{[INK, GD, INK, GD][i]}"/>'
                 + _lines(50, yy+9, [w, w-30], 8, 4, "#8796AD") + f'<rect x="134" y="{yy+11}" width="24" height="9" rx="4.5" fill="{tag}" fill-opacity=".35"/>')
    search = f'<rect x="16" y="34" width="150" height="20" rx="10" fill="#FFFFFF" stroke="{LINE}"/><circle cx="30" cy="44" r="4" fill="none" stroke="#8796AD" stroke-width="1.5"/><rect x="40" y="42" width="60" height="4" rx="2" fill="{MUTE}"/>'
    win = _window(30, 44, 182, 228, search + jobs)
    card = (f'<g transform="translate(226 64)"><rect width="140" height="150" rx="12" fill="#0E2546" stroke="{G}" stroke-opacity=".45"/>'
            f'<circle cx="38" cy="38" r="16" fill="{G}" fill-opacity=".2" stroke="{G}"/><circle cx="38" cy="34" r="5" fill="{G}"/><path d="M28 46 q10 -10 20 0" fill="{G}"/>'
            + _lines(62, 30, [62, 44], 9, 4, "#8796AD") +
            f'<rect x="16" y="70" width="108" height="6" rx="3" fill="{G}" fill-opacity=".25"/><rect x="16" y="70" width="80" height="6" rx="3" fill="{G}"/>'
            + _lines(16, 88, [96, 80, 88], 10, 4, "#8796AD") +
            f'<g transform="translate(104 116)"><circle r="14" fill="{G}" fill-opacity=".18" stroke="{G}"/><path d="M-8 2 L8 -4 L4 6 L1 2 Z" fill="{G}"/></g></g>')
    return win + card

ART = {"andhrapatham": news_a, "ap-dandora": news_b, "godownwala": inventory, "hospital-hub": hospital, "meebuddy": local_commerce, "livebreak": news_feed, "careercova": careers}

def art_svg(slug, name):
    return (f'<svg class="product-art" viewBox="0 0 400 300" role="img" aria-label="Illustration of the {name} app" preserveAspectRatio="xMidYMid slice">'
            f'<defs><radialGradient id="pg-{slug}" cx="85%" cy="12%" r="110%"><stop offset="0" stop-color="#16396A"/><stop offset=".62" stop-color="#041229"/></radialGradient></defs>'
            f'<rect width="400" height="300" fill="url(#pg-{slug})"/>'
            f'<path d="M0 262 C120 230 260 300 400 236" fill="none" stroke="{G}" stroke-opacity=".35" stroke-width="1"/>'
            f'<path d="M0 278 C140 250 250 310 400 256" fill="none" stroke="{G}" stroke-opacity=".18" stroke-width="1"/>'
            + '<g transform="translate(12 10)">' + ART[slug]() + '</g></svg>')
