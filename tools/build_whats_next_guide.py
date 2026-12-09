#!/usr/bin/env python3
"""Build the client-facing "What's next" quick guide PDF (one page).
Usage: python3 tools/build_whats_next_guide.py [output_path]   (run from the kit root)"""
import os, sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch

K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(K, 'client-package', "PGA - AI Chief of Staff - What's Next Quick Guide.pdf")
NAVY = colors.HexColor('#1F3A5F'); LIGHT = colors.HexColor('#EEF2F7'); ACCENT = colors.HexColor('#C8A24A')
ss = getSampleStyleSheet()
H1 = ParagraphStyle('h1', parent=ss['Title'], fontSize=22, leading=27, textColor=NAVY, alignment=0, spaceAfter=4)
SUB = ParagraphStyle('sub', parent=ss['Normal'], fontSize=10.5, leading=14, textColor=colors.HexColor('#555555'), spaceAfter=4)
H2 = ParagraphStyle('h2', parent=ss['Heading2'], fontSize=12, textColor=NAVY, spaceBefore=5, spaceAfter=2)
B = ParagraphStyle('b', parent=ss['Normal'], fontSize=9.2, leading=12)
BL = ParagraphStyle('bl', parent=B, leftIndent=12, bulletIndent=2)
MONO = ParagraphStyle('mono', parent=B, fontName='Courier', fontSize=8.4, leading=10)
SM = ParagraphStyle('sm', parent=B, fontSize=8, leading=10, textColor=colors.HexColor('#666666'))

def box(rows, bg=LIGHT, bar=NAVY, w=7.0):
    t = Table([[r] for r in rows], colWidths=[w * inch])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), bg), ('LINEBEFORE', (0, 0), (0, -1), 3, bar),
                           ('LEFTPADDING', (0, 0), (-1, -1), 10), ('TOPPADDING', (0, 0), (-1, -1), 1),
                           ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]))
    return t

s = []
s.append(Paragraph('Say “What’s next”', H1))
s.append(Paragraph('Reset your day in two words. Your chief of staff hands you an up-to-date to-do list, '
                   'sorted by the kind of attention each item needs, with a first draft already waiting.', SUB))

s.append(Paragraph('When to use it', H2))
s.append(Paragraph('Any time you surface and wonder what to do: first thing, after a meeting, when you finish a '
                   'block of work, or when the day has gone sideways. Think of it as tapping a great assistant on '
                   'the shoulder and asking, “Where are we?”', B))

s.append(Paragraph('What it does', H2))
for x in ['<b>Checks everything first.</b> Email, Slack or Teams, calendar and meeting notes, for new asks and for '
          'what’s already done. A reply you already sent drops off the list, so you never see stale items.',
          '<b>Groups your list</b> so you can pick by mindset and time:',
          ]:
    s.append(Paragraph(x, BL, bulletText='•'))
grp = Table([[Paragraph('<b>Focus work</b>', B), Paragraph('Bigger items that need a block of focused time: '
                                                           'proposals, documents, analysis. Shows the next step, time needed and due date.', B)],
             [Paragraph('<b>Quick hits</b>', B), Paragraph('Email and chat replies, approvals and short asks, '
                                                           'about 10 minutes or less. Longest-waiting first.', B)],
             [Paragraph('<b>Waiting on others</b>', B), Paragraph('Only when something you’re owed is due or late.', B)],
             [Paragraph('<b>Decide</b>', B), Paragraph('At most one decision, with a recommendation. Reply A or B.', B)]],
            colWidths=[1.35 * inch, 5.35 * inch])
grp.setStyle(TableStyle([('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, LIGHT]), ('LEFTPADDING', (0, 0), (-1, -1), 6),
                         ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
                         ('LINEBELOW', (0, -1), (-1, -1), 0.5, NAVY)]))
s.append(Table([['', grp]], colWidths=[0.3 * inch, 6.7 * inch], style=[('LEFTPADDING', (0, 0), (-1, -1), 0)]))
s.append(Paragraph('<b>Has a first draft ready</b> for each item, so you review instead of starting from scratch: '
                   'email replies sit in your Drafts folder, Slack replies come as text to copy, and bigger work '
                   'comes as a first draft or outline. Each line says <i>Draft ready</i>, <i>Drafting</i> (with a time) '
                   'or <i>Needs you</i> (what’s missing).', BL, bulletText='•'))

s.append(Paragraph('What you’ll see', H2))
ex = ["What’s next · 1:40pm",
      "Focus work",
      "- Q1 pricing proposal · finish section 3 · ~45 min · due Fri · Draft ready",
      "- Board update · outline approved, write intro · ~30 min · Drafting (ready 3pm)",
      "Quick hits",
      "- Sam (Acme) · confirm Thursday call · Draft ready in Drafts",
      "- Priya (Slack) · thumbs-up on budget · Draft ready, copy below",
      "Waiting on others",
      "- Legal · contract redlines · since Mon",
      "Decide: move Thursday 1:1 to Friday? Recommend A (frees prep time). Reply A/B."]
s.append(box([Paragraph(x.replace('&', '&amp;'), MONO) for x in ex]))

s.append(Paragraph('How to work the list', H2))
tips = [('“Send the Sam reply”', 'You send it from Drafts. Your chief of staff never sends for you.'),
        ('“Shorter” / “warmer” / “add the price”', 'Edits the draft and shows the new version.'),
        ('“Draft the board intro now”', 'Drafts that item right away.'),
        ('“Done with the proposal” / “Drop the Legal item”', 'Updates the list. It also checks your sent mail and Slack on its own.'),
        ('“Group by client instead”', 'Changes how the list is grouped from now on.')]
tt = Table([[Paragraph(f'<b>{a}</b>', B), Paragraph(b, B)] for a, b in tips], colWidths=[2.6 * inch, 4.4 * inch])
tt.setStyle(TableStyle([('ROWBACKGROUNDS', (0, 0), (-1, -1), [colors.white, LIGHT]), ('LEFTPADDING', (0, 0), (-1, -1), 6),
                        ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
s.append(tt)

s.append(Paragraph('It also runs on its own', H2))
s.append(Paragraph('Your morning brief includes the list automatically. Through the day, each check-in quietly picks up '
                   'new to-dos and starts their drafts, so they’re ready when you ask. It never sends, posts or deletes '
                   'anything: you stay in control of everything that goes out.', B))
s.append(Spacer(1, 4))
s.append(Paragraph('Precision Growth Advisors · Executive AI Chief of Staff™ · Quick guide v1 · December 2026', SM))

def foot(c, d):
    c.setFillColor(ACCENT); c.rect(0.75 * inch, 10.55 * inch, 7.0 * inch, 2.5, stroke=0, fill=1)

SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.75 * inch, rightMargin=0.75 * inch, topMargin=0.55 * inch,
                  bottomMargin=0.4 * inch, title="What's Next Quick Guide").build(s, onFirstPage=foot)
print('wrote', OUT)
