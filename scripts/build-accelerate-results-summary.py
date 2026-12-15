#!/usr/bin/env python3
"""Build the post-show Accelerate results summary (one page per division, a combined page and a deal appendix).

    python3 scripts/build-accelerate-results-summary.py <show>-results.json <show>-results.html

Then print the HTML to PDF with a headless browser, for example:

    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
        --no-pdf-header-footer --print-to-pdf=<show>-results.pdf <show>-results.html

The show file format is in .agents/skills/lumenis-accelerate-results-summary/SKILL.md
("Show file"); an invented example is in that skill's references folder. Every total,
rate and table is worked out here from the deal list, so a corrected deal only needs
changing in one place. Never commit a real show file to this repository.
"""
import html
import json
import sys
from collections import OrderedDict

DIVISIONS = ('Aesthetics', 'Vision')
COLORS = {'Aesthetics': ('#f8bcae', '#1d1d1d'), 'Vision': ('#5591f5', '#ffffff'), 'Combined': ('#111111', '#ffffff')}


def money(v):
    s = f"${int(abs(v) + 0.5):,}"  # round half up
    return ('−' + s) if v < 0 else s


def pct(v):
    return f"{int(v * 100 + 0.5)}%" if v >= 0 else f"−{int(-v * 100 + 0.5)}%"


def lift(v):
    p = int(abs(v) * 100 + 0.5)
    return ('+' if v > 0 and p else ('−' if v < 0 and p else '')) + f"{p}%"


def e(text):
    return html.escape(str(text))


def plural(n, one, many):
    return f"{n} {one if n == 1 else many}"


def describe(deals):
    cap = sum(1 for d in deals if d['kind'] == 'capital')
    svc = len(deals) - cap
    parts = [plural(cap, 'capital deal', 'capital deals')] if cap else []
    if svc:
        parts.append(plural(svc, 'service contract', 'service contracts'))
    return ' + '.join(parts) if parts else 'no deals'


def totals(deals):
    return sum(d['amount'] for d in deals), len(deals)


def metrics(deals, pipeline, ev):
    v, n = totals(deals)
    return dict(sales=money(v), conv=pct(v / pipeline) if pipeline else '–',
                lift=lift(v / ev - 1) if ev else '–', inc=money(v - ev),
                asp=money(v / n) if n else '–')


def load(path):
    show = json.load(open(path))
    for d in show['deals']:
        assert d['division'] in DIVISIONS, f"unknown division: {d['division']}"
        assert d.get('kind', 'capital') in ('capital', 'service'), f"unknown kind: {d.get('kind')}"
        d.setdefault('kind', 'capital')
        d['amount'] = float(d['amount'])
        d['attended'] = d.get('attended', 'no')
        assert d['attended'] in ('checked-in', 'rep-reported', 'no'), f"unknown attended value: {d['attended']}"
    return show


def is_att(d):
    return d['attended'] != 'no'


def kpis(color, lead, att, lead_desc, att_desc):
    return f'''<div class="kpis" style="border-top:6px solid {color}">
 <div class="k"><div class="kl">LEADERSHIP REPORTED</div><div class="kv">{lead['sales']}</div><div class="ks">Actual sales ({e(lead_desc)})</div>
  <div class="kr"><div><div class="kv2">{lead['conv']}</div><div class="ks">Pipeline conversion</div></div><div><div class="kv2">{lead['lift']}</div><div class="ks">Lift vs. expected value</div></div></div></div>
 <div class="k grey"><div class="kl">ATTENDED (ON-SITE + PULL-THROUGH)</div><div class="kv">{att['sales']}</div><div class="ks">{('Actual sales (' + e(att_desc) + ')') if att_desc != 'no deals' else 'No deals from accounts that attended'}</div>
  <div class="kr"><div><div class="kv2">{att['conv']}</div><div class="ks">Pipeline conversion</div></div><div><div class="kv2">{att['lift']}</div><div class="ks">Lift vs. expected value</div></div></div></div>
</div>'''


def attendance(a, th, bold=False):
    b = ' style="font-weight:700"' if bold else ''
    rows = ''
    for label, k in (('People', 'people'), ('Accounts', 'accounts')):
        r = a[k]
        tot = r['prospect'] + r['rep_only']
        rows += (f'<tr{b}><td>{label}</td><td class="n">{r["prospect"]}</td><td class="n">{r["rep_only"]}</td>'
                 f'<td class="n">{tot}</td><td class="n">{r["checked_in"]}</td><td class="n">{pct(r["checked_in"] / tot) if tot else "–"}</td></tr>')
    return f'''<h3>Attendance: registered vs. checked in</h3>
<table><tr {th}><th></th><th class="n">Prospect registered</th><th class="n">Rep registered only</th><th class="n">Total signed up</th><th class="n">Checked in</th><th class="n">% checked in</th></tr>{rows}</table>'''


def products_table(deals, th):
    groups = OrderedDict()
    for d in sorted(deals, key=lambda d: (d['kind'] == 'service', -d['amount'])):
        groups.setdefault(d.get('product') or d['kind'], []).append(d)
    out = (f'<h3>Products sold</h3><table><tr {th}><th>Product</th><th class="n">Leadership units</th><th class="n">Leadership ASP</th>'
           '<th class="n">Attendee units</th><th class="n">Attendee ASP</th></tr>')
    for name, ds in groups.items():
        v, n = totals(ds)
        av, an = totals([d for d in ds if is_att(d)])
        out += (f'<tr><td>{e(name)}</td><td class="n">{n}</td><td class="n">{money(v / n)}</td>'
                f'<td class="n">{an or "–"}</td><td class="n">{money(av / an) if an else "–"}</td></tr>')
    v, n = totals(deals)
    av, an = totals([d for d in deals if is_att(d)])
    out += (f'<tr class="tot"><td>Total</td><td class="n">{n}</td><td class="n">{money(v / n) if n else "–"}</td>'
            f'<td class="n">{an}</td><td class="n">{money(av / an) if an else "–"}</td></tr></table>')
    return out


def cell(ds, word=True):
    v, n = totals(ds)
    return f"{plural(n, 'deal', 'deals') if word else n}, {money(v)}"


def page(show, div):
    bg, fg = COLORS[div]
    th = f'style="background:{bg};color:{fg}"'
    deals = show['deals'] if div == 'Combined' else [d for d in show['deals'] if d['division'] == div]
    if div == 'Combined':
        p = sum(show['pipeline'][x]['open'] for x in DIVISIONS)
        ev = sum(show['pipeline'][x]['expected_value'] for x in DIVISIONS)
        att_counts = {k: {f: sum(show['attendance'][x][k][f] for x in DIVISIONS) for f in ('prospect', 'rep_only', 'checked_in')}
                      for k in ('people', 'accounts')}
    else:
        p, ev = show['pipeline'][div]['open'], show['pipeline'][div]['expected_value']
        att_counts = show['attendance'][div]
    attd = [d for d in deals if is_att(d)]
    lead_m, att_m = metrics(deals, p, ev), metrics(attd, p, ev)
    lead_total = totals(deals)[0]
    att_desc = describe(attd) + (f', {pct(totals(attd)[0] / lead_total)} of total' if div == 'Combined' and lead_total else '')
    h = f'''<div class="page">
<div class="title" style="background:{bg};color:{fg}">{e(show['event'])} ({e(show['dates'])}): {div}</div>
<div class="def"><b>LEADERSHIP REPORTED</b> = every deal closed at the show, including buyers who did not attend. &nbsp; <b>ATTENDED</b> = deals from accounts that attended the show: on-site sales plus pull-through after the show.</div>
<div class="pipe"><b>Pipeline going into the show: {money(p)}</b> open pipeline (stages 1–6) · expected value <b>{money(ev)}</b> ({e(show['pipeline_source'])})</div>
{kpis(bg, lead_m, att_m, describe(deals), att_desc)}
{attendance(att_counts, th, bold=div == 'Combined')}'''
    if div != 'Combined':
        h += f'<p class="note">{e(show["attendance_note"])}</p>'
        h += f'''<h3>Sales metrics</h3>
<table><tr {th}><th>Metric</th><th class="n">Leadership reported</th><th class="n">Attendees only</th></tr>
<tr><td>Actual sales (incl. service)</td><td class="n">{lead_m['sales']}</td><td class="n">{att_m['sales']}</td></tr>
<tr><td>Pipeline conversion rate</td><td class="n">{lead_m['conv']}</td><td class="n">{att_m['conv']}</td></tr>
<tr><td>Lift vs. expected value</td><td class="n">{lead_m['lift']}</td><td class="n">{att_m['lift']}</td></tr>
<tr><td>Incremental value (show value)</td><td class="n">{lead_m['inc']}</td><td class="n">{att_m['inc']}</td></tr>
<tr><td>Average sale price (per purchase)</td><td class="n">{lead_m['asp']}</td><td class="n">{att_m['asp']}</td></tr></table>'''
        h += products_table(deals, th)
        if show.get('division_notes', {}).get(div):
            h += f'<p class="note">{e(show["division_notes"][div])}</p>'
    else:
        per = {}
        for x in DIVISIONS:
            ds = [d for d in show['deals'] if d['division'] == x]
            px, evx = show['pipeline'][x]['open'], show['pipeline'][x]['expected_value']
            per[x] = (metrics(ds, px, evx), metrics([d for d in ds if is_att(d)], px, evx))
        per['Combined'] = (lead_m, att_m)
        h += '''<h3>Sales metrics</h3>
<table class="sm"><tr><th style="background:#111"></th><th colspan="2" class="n" style="background:#f8bcae;color:#1d1d1d">Aesthetics</th><th colspan="2" class="n" style="background:#5591f5;color:#fff">Vision</th><th colspan="2" class="n" style="background:#111;color:#fff">Combined</th></tr>
<tr class="sub"><th>Metric</th>''' + '<th class="n">Leadership reported</th><th class="n">Attendees only</th>' * 3 + '</tr>'
        for label, key in (('Actual sales (incl. service)', 'sales'), ('Pipeline conversion', 'conv'),
                           ('Lift vs. expected value', 'lift'), ('Incremental value', 'inc'), ('Average sale price', 'asp')):
            h += f'<tr><td>{label}</td>' + ''.join(f'<td class="n">{per[x][i][key]}</td>' for x in (*DIVISIONS, 'Combined') for i in (0, 1)) + '</tr>'
        h += '</table>'
        h += (f'<h3>Leadership reported vs. attended</h3><table><tr {th}><th>Deals closed at the show</th><th class="n">Leadership reported</th>'
              '<th class="n">Attended</th><th class="n">Bought without attending</th></tr>')
        groups = [(f'{x} capital', [d for d in show['deals'] if d['division'] == x and d['kind'] == 'capital']) for x in DIVISIONS]
        groups.append(('Service contracts', [d for d in show['deals'] if d['kind'] == 'service']))
        for label, ds in groups:
            if not ds:
                continue
            word = label != 'Service contracts'
            h += (f'<tr><td>{label}</td><td class="n">{cell(ds, word)}</td><td class="n">{cell([d for d in ds if is_att(d)], word)}</td>'
                  f'<td class="n">{cell([d for d in ds if not is_att(d)], word)}</td></tr>')
        h += (f'<tr class="tot"><td>Total</td><td class="n">{cell(deals, False)}</td><td class="n">{cell(attd, False)}</td>'
              f'<td class="n">{cell([d for d in deals if not is_att(d)], False)}</td></tr></table>')
        rep = [d for d in deals if d['attended'] == 'rep-reported']
        if rep:
            h += (f'<p class="note">Attended includes {e(", ".join(d["account"] for d in rep))} ({money(totals(rep)[0])}): '
                  'reported at the show by their rep but not on the check-in list.</p>')
        cmp_ = show.get('comparison')
        if cmp_:
            h += (f'<h3>{e(show["event_short"])} vs. {e(cmp_["event"])} <span class="small">{e(cmp_["window_note"])}</span></h3>'
                  f'<table><tr {th}><th>Closed won (capital)</th><th class="n">{e(cmp_["event"])} (leadership)</th>'
                  f'<th class="n">{e(show["event_short"])} (leadership)</th><th class="n">{e(show["event_short"])} (attended)</th></tr>')
            all_cap = []
            for x in DIVISIONS:
                cap = [d for d in show['deals'] if d['division'] == x and d['kind'] == 'capital']
                all_cap += cap
                c = cmp_['capital'][x]
                h += (f'<tr><td>{x}</td><td class="n">{plural(c["deals"], "deal", "deals")}, {money(c["amount"])}</td>'
                      f'<td class="n">{cell(cap)}</td><td class="n">{cell([d for d in cap if is_att(d)])}</td></tr>')
            cd = sum(cmp_['capital'][x]['deals'] for x in DIVISIONS)
            ca = sum(cmp_['capital'][x]['amount'] for x in DIVISIONS)
            h += (f'<tr class="tot"><td>Total capital</td><td class="n">{plural(cd, "deal", "deals")}, {money(ca)}</td>'
                  f'<td class="n">{cell(all_cap)}</td><td class="n">{cell([d for d in all_cap if is_att(d)])}</td></tr></table>')
        if show.get('takeaways'):
            h += '<h3>Takeaways</h3><ul>' + ''.join(f'<li>{t}</li>' for t in show['takeaways']) + '</ul>'
        if show.get('footnote'):
            h += f'<p class="note">{e(show["footnote"])}</p>'
    return h + '</div>'


ATTENDED_TEXT = {'checked-in': 'Checked in', 'rep-reported': 'Rep-reported (not checked in)', 'no': 'Did not check in'}


def appendix(show):
    """Every counted deal, by division: where it was found and how it was counted."""
    h = (f'<div class="page"><div class="title" style="background:#111;color:#fff">Appendix: every deal counted ({e(show["event_short"])})</div>'
         '<div class="def"><b>Leadership reported</b> ✓ = counted in leadership-reported sales (Won in Salesforce, closed on or after show day). '
         '<b>Attended</b> ✓ = counted in attended (on-site + pull-through) sales; ✓* = the rep reports the customer was at the show but nobody from the account checked in. '
         '<b>How it was counted</b> = where the deal was reported or found (tracker, show campaign, rep email, account sweep), then the attendance basis. Amounts are always the Salesforce amount.</div>')
    for div in DIVISIONS:
        bg, fg = COLORS[div]
        ds = sorted([d for d in show['deals'] if d['division'] == div], key=lambda d: (d['kind'] == 'service', -d['amount']))
        if not ds:
            continue
        h += (f'<h3>{div}</h3><table class="ap"><tr style="background:{bg};color:{fg}"><th>Account</th><th>Rep</th><th>Product</th>'
              '<th class="n">Closed</th><th class="n">Amount</th><th class="c">Leadership reported</th><th class="c">Attended</th><th>How it was counted</th></tr>')
        for d in ds:
            mark = {'checked-in': '✓', 'rep-reported': '✓*', 'no': ''}[d['attended']]
            how = '; '.join(x for x in (', '.join(d.get('found_in', [])), d.get('note') or ATTENDED_TEXT[d['attended']]) if x)
            h += (f'<tr><td>{e(d["account"])}</td><td>{e(d.get("rep", ""))}</td><td>{e(d.get("product_detail") or d.get("product", ""))}</td>'
                  f'<td class="n">{e(d.get("close_date", ""))}</td><td class="n">{money(d["amount"])}</td><td class="c">✓</td><td class="c">{mark}</td><td>{e(how)}</td></tr>')
        v, n = totals(ds)
        av, an = totals([d for d in ds if is_att(d)])
        h += (f'<tr class="tot"><td colspan="4">Total ({plural(n, "deal", "deals")}; attended {an})</td><td class="n">{money(v)}</td>'
              f'<td class="c">{money(v)}</td><td class="c">{money(av)}</td><td></td></tr></table>')
    if show.get('appendix_note'):
        h += f'<p class="note">{e(show["appendix_note"])}</p>'
    return h + '</div>'


CSS = '''@page{size:Letter;margin:0.45in 0.55in}
table.ap td,table.ap th{font-size:8pt;padding:1.5px 4px;line-height:1.15}.c{text-align:center}
body{font-family:Calibri,Carlito,"Segoe UI",Arial,sans-serif;color:#1d1d1d;font-size:10.5pt;margin:0}
.page{page-break-after:always}.page:last-child{page-break-after:auto}
.title{font-size:19pt;font-weight:700;padding:3px 6px;margin-bottom:10px}
.def{border:1.5px solid #111;padding:5px 8px;font-size:9.5pt;margin-bottom:8px}
.pipe{background:#efefef;padding:3px 6px;font-size:10pt;margin-bottom:6px}
.kpis{display:flex;margin-bottom:8px}
.k{flex:1;padding:9px 14px}.grey{background:#edf0f3}
.kl{font-size:8.5pt;font-weight:700;letter-spacing:1.2px;margin-bottom:6px}
.kv{font-size:23pt;font-weight:700;line-height:1.1}
.kv2{font-size:15pt;font-weight:700;margin-top:6px}
.ks{font-size:8.5pt;color:#555}
.kr{display:flex;gap:60px}
h3{font-size:11.5pt;margin:6px 0 2px}
.small{font-size:8pt;font-weight:400;color:#555}
table{width:100%;border-collapse:collapse;margin-bottom:3px}
th{text-align:left;font-weight:600;padding:3px 8px;font-size:9pt}
td{padding:1.5px 8px;border-bottom:1px solid #d6d6d6;font-size:9.5pt}
.n{text-align:right}
tr.tot td{border-top:1.5px solid #111}
table.sm tr.sub th{background:#111;color:#fff;font-size:8.5pt}
.note{font-size:8pt;color:#555;margin:2px 0 6px}
ul{margin:2px 0 4px;padding-left:14px;font-size:9.5pt}li{margin-bottom:2px}'''


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    show = load(sys.argv[1])
    body = ''.join(page(show, d) for d in (*DIVISIONS, 'Combined')) + appendix(show)
    doc = f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{e(show["event"])} Results Summary</title><style>{CSS}</style></head><body>{body}</body></html>'
    open(sys.argv[2], 'w').write(doc)
    for div in (*DIVISIONS, 'Combined'):
        ds = show['deals'] if div == 'Combined' else [d for d in show['deals'] if d['division'] == div]
        v, n = totals(ds)
        av, an = totals([d for d in ds if is_att(d)])
        print(f"{div}: leadership {n} deals {money(v)} | attended {an} deals {money(av)}")


if __name__ == '__main__':
    main()
