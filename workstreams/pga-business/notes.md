# Precision Growth Advisors (own business)
- Offer: AI chief of staff deployments (Starter Kit v2)
- Pipeline, positioning, content, admin.

## Pipeline
| Prospect | Status | Notes |
|---|---|---|
| The Talent School | Closed, did not convert (as of 2026-12-01) | Materials in Drive: PGA folder > Talent School (incl. School Choice Tracker). Reusable as a sample of past work. |
| LumenGeo (CEO Leandre Adifon) | New prospect 2026-12-05 | Consulting hours → CoS → possible sales/marketing lead after raise. See workstreams/lumengeo. |
| Oatey (CEO) | Active prospect (as of 2026-12-01) | AI chief-of-staff deployment. Not yet signed. Details in workstreams/oatey/notes.md. |

## Services (as of 2026-12-01)
1. Revenue Precision Audit™ (diagnose) 2. Growth Execution Sprint™ (deploy) 3. Fractional Growth Advisory™ (sustain)
4. **Executive AI Chief of Staff™ (new):** build and implement an AI chief of staff for busy executives.
   - Launch plan: Founding Client Program, low cost or free in exchange for a testimonial.
   - Pilot 1: a family member (in progress). Then approach Neal, Oatey CEO, who was very interested ~2 weeks ago.
   - One-pager drafted 2026-12-01.
   - Pricing (2026-12-01): list $5,000 build; optional $750/mo tune-up; +$2,500 per additional exec. Founding clients: $5,000 value, complimentary for testimonial.

## Brand (print and documents), from PGA_Services_Overview.pdf
- Navy #1E3870 (header, footer, card headers, titles) · Gold #C9A227 (rules, numbers, highlights) · Background #F4F7FB · Pale gold #F5E9C0 (pills)
- Font: Calibri (Carlito as a stand-in). All-caps navy section titles with a short gold underline. White cards with soft shadow.
- Header: PRECISION GROWTH ADVISORS · tagline "The experience of a large firm. The accountability of a boutique firm." · gold italic "Building AI-Enhanced Revenue Systems"
- Footer: website, email, BOOK A FREE STRATEGY CALL + Calendly link, (c) 2026 Precision Growth Advisors, LLC
- Note: the website uses a different look (black/gold, Playfair). Use navy/gold for all PGA documents.
| Jules (pilot 1) | Setup session 2026-12-03 5:00pm | First CoS build; founding client / testimonial. |

## Website survey (precisiongrowthadv.com/survey)
- Emails sent by EmailJS (service_lcjdalq; results template_p89oqke; lead alert template_ksxwr0p) through the PGA Gmail.
- 2026-12-04 outage: "Gmail_API: Invalid grant", and the page hides send errors from visitors. Fix: EmailJS > Email Services > service > Disconnect, then Connect Account (tick "send email on your behalf").
- Reconnect EmailJS after any Google password change or security reset.
- Keep template subjects simple (one placeholder). A bad {{ }} anywhere in a template gives the subject "One or more dynamic variables are corrupted".
- Site hosted on Netlify (project golden-beijinho-f5193a); domain at Squarespace DNS.
- 2026-12-04: patched survey.html (in website/) adds Netlify Forms backup ("survey-leads") and a visible email-failure notice. Deployed via Netlify Drop 2026-12-04; results email verified.
- 2026-12-04: CoS one-pager FINAL (streamlined; steps: Learn Your World Day 1 / Go Live Day 2 / Coach & Refine Days 14 & 30; "Personalized Setup & 30-Day Coaching", $5,000 value, no charge for founding clients). Source HTML in collateral/.
- 2026-12-07: Dan Mills (owner, Accent Heating and Cooling; friend, Rotary) met Dave Fri 2026-12-04, very interested in the AI Chief of Staff. Dave sent him the one-pager himself from his PGA email (2026-12-07). My Gmail draft r8413980213749412688 (personal account) is redundant; Dave to delete it.
- 2026-12-07: Dan Mills as founding-client prospect: Dave will decide after Dan responds.
- 2026-12-18: Security & Data Protection Overview (2 pages, for client IT teams; first use: Neal/Oatey) → collateral/PGA_AI_Chief_of_Staff_Security_Overview.pdf (source ai-cos-security-overview.html). Facts from Anthropic Trust Center, Claude Code data-usage and cloud docs, DPA (Dec 2026). Re-verify before each use; terms change. Drive: 1tJr_Qsfk7tS_d8MVlayhTOgH7qBXi8FD (v3, Team price shown as $120/mo total for both seats); v1 1Dmrz-KNI0O2NUt3qlx67F96dVpqti_h7 and v2 1XYcv8KF7MkhfvIOTgxJzWSDMVps-zziH renamed SUPERSEDED. Prices from claude.com/pricing 12-18: Team std $20/$25, premium $100/$125 (annual/monthly), 2-seat min, mix allowed; Pro $20; Max $100; Enterprise $20/seat + usage, 20-seat min.
- 2026-12-18: Mutual NDA template v1.0 for the AI Chief of Staff (collateral/legal/PGA_Mutual_NDA_AI_Chief_of_Staff.docx + .pdf; built by tools/build_pga_nda.js). Covers PGA Materials (no copying, derivatives, competing use, prompt extraction) and Company data (no training, no cross-client use). Placeholders highlighted. Needs attorney review before first use. Drive: docx 1e87ciFiZvmesMunPpqeuwfGlSF4JXMzN, pdf 1hX1OY3RdpVO_MDbjr-f0FvhrRXeSxxYw (PGA folder).
