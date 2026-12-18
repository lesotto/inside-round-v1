from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re
ACC=RGBColor(0x1E,0x5A,0x47)
d=Document()
st=d.styles["Normal"]; st.font.name="Calibri"; st.font.size=Pt(10.5)
for s in d.sections: s.left_margin=s.right_margin=Inches(0.9); s.top_margin=s.bottom_margin=Inches(0.8)
for n in ("Heading 1","Heading 2"):
    d.styles[n].font.color.rgb=ACC; d.styles[n].font.name="Calibri"
def link(p,text,url):
    r=p.part.relate_to(url,"http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",is_external=True)
    h=OxmlElement("w:hyperlink"); h.set(qn("r:id"),r)
    run=OxmlElement("w:r"); pr=OxmlElement("w:rPr")
    c=OxmlElement("w:color"); c.set(qn("w:val"),"1E5A47"); u=OxmlElement("w:u"); u.set(qn("w:val"),"single")
    pr.append(c); pr.append(u); run.append(pr); t=OxmlElement("w:t"); t.text=text; t.set(qn("xml:space"),"preserve"); run.append(t); h.append(run); p._p.append(h)
def para(txt,style=None):
    """Markdown-ish: [text](url) links, **bold**."""
    p=d.add_paragraph(style=style)
    for part in re.split(r"(\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*)",txt):
        m=re.match(r"\[([^\]]+)\]\(([^)]+)\)",part)
        if m: link(p,m.group(1),m.group(2))
        elif part.startswith("**"): p.add_run(part[2:-2]).bold=True
        elif part: p.add_run(part)
    return p
def bullets(items,num=False):
    for i in items: para(i,"List Number" if num else "List Bullet")
def table(rows,widths=None):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style="Light Grid Accent 1"
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            cell=t.cell(i,j); cell.text=""
            p=cell.paragraphs[0]
            for part in re.split(r"(\[[^\]]+\]\([^)]+\))",v):
                m=re.match(r"\[([^\]]+)\]\(([^)]+)\)",part)
                if m: link(p,m.group(1),m.group(2))
                elif part: rr=p.add_run(part); rr.bold=(i==0)
            for rr in p.runs: rr.font.size=Pt(9)
            if widths: cell.width=Inches(widths[j])
    d.add_paragraph()
def img(path,w=6.6,cap=None):
    d.add_picture(path,width=Inches(w)); d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
    if cap:
        p=d.add_paragraph(cap); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.runs[0].font.size=Pt(8.5); p.runs[0].italic=False; p.runs[0].font.color.rgb=RGBColor(0x66,0x66,0x66)

S=dict(al="https://www.angellist.com/pricing/spvs",alh="https://help.angellist.com/hc/en-us/articles/36051437392781-What-are-the-costs-associated-with-running-an-SPV-on-AngelList",
 syd="https://sydecar.io/pricing",vcb="https://vcbeast.com/best-spv-platforms",lw="https://www.sec.gov/rules-regulations/no-action-interpretive-exemptive-letters/division-corporation-finance-no-action/latham-watkins-503c-031225",
 fd="https://www.sec.gov/about/divisions-offices/division-corporation-finance/frequently-asked-questions-answers-form-d",qv="https://www.federalregister.gov/documents/full_text/html/2024/08/30/2024-19229.html",
 hb="https://www.congress.gov/119/crec/2025/12/01/171/200/modified/CREC-2025-12-01-pt1-PgH4950.htm",era="https://www.sec.gov/resources-small-businesses/capital-raising-building-blocks/investment-advisers",
 adv="https://www.sec.gov/files/formadv-instructions.pdf",av="https://www.av.vc/syndicates",gpl="https://thegpledger.com/compare/ai-lp-reporting-fund-administration",
 cj="https://aifintechindex.com/compare/carta-vs-juniper-square",qw="https://huggingface.co/Qwen/Qwen3-30B-A3B",mk="https://github.com/arcee-ai/mergekit/blob/main/docs/moe.md",ol="https://arxiv.org/html/2409.02060v2")
APP="https://www.perplexity.ai/computer/a/inside-round-wGKX7UTyTQ.130QJvuJeUg"; GH="https://github.com/lesotto/inside-round-v1"

t=d.add_paragraph(); r=t.add_run("Inside Round"); r.font.size=Pt(30); r.font.color.rgb=ACC; r.bold=True
t=d.add_paragraph(); r=t.add_run("Blueprint for a deal-by-deal private investing platform for corporate professionals, with an automated back office and a purpose-built mixture-of-experts model"); r.font.size=Pt(13)
para(f"Prepared for Chad by Les Ottolenghi · December 17, 2026 · Working demo: [Inside Round app]({APP}) · Code: [GitHub inside-round-v1]({GH}) (private)")
para("**Reading note.** Companies, deals, investor data and the operating cycle in the demo are simulated. Regulatory rules and vendor prices link to their sources. Cost and pricing figures are planning estimates, not quotes. Nothing here is legal or tax advice; securities counsel must review the structure before launch.")

d.add_heading("1. Executive summary",1)
bullets([
 "**The product.** A members-only app where Fortune 500 and other senior corporate professionals review one private growth deal at a time, commit with a few taps, track every holding with a daily newsfeed, ask questions about any deal, and build venture skill through a points-and-levels program called Venture IQ.",
 "**The business design.** One special purpose vehicle (SPV, a single-deal LLC) per deal. Five software agent lanes run investor relations, bookkeeping, compliance, fund administration and legal documents. People approve anything that leaves the building: filings, investor emails, wires and counsel sign-off.",
 "**Why now.** A March 2025 SEC staff letter lets a sponsor verify accredited investors for publicly marketed Rule 506(c) deals with a $200,000 minimum check plus written representations ([SEC Latham & Watkins no-action letter](%s)). That removes the heaviest piece of investor paperwork for exactly this audience." % S["lw"],
 "**The economics.** At 60 deals a year, the modeled automated backbone costs about $403,000 versus about $1.28 million for outsourced SPV administration plus an operations staff, a 69%% reduction (planning estimate built from [AngelList SPV pricing](%s) and [Sydecar pricing](%s))." % (S["al"],S["syd"]),
 "**The model.** IR-MoE-6, a six-expert mixture-of-experts router trained in this build, sends every question to the right two experts and tools. It scored 87.3% on question phrasings it never saw in training, runs in the browser in about a millisecond, and has a documented path to a generative 6x1.5B expert model.",
])

d.add_heading("2. Who it serves and why it works",1)
para("Corporate leaders already trade views on private companies; the platform turns that conversation into a disciplined practice. Three things make the audience distinct:")
bullets(["**Operator edge.** A supply-chain head can pressure-test a logistics robotics deal better than a generalist. The deal room asks each member why their seat matters and captures that diligence for the group.",
 "**Employer constraints.** Members often work under outside-investment and insider policies. The platform screens every deal for conflicts with the member's employer and drafts a pre-clearance request before money moves.",
 "**Career arc.** Members want to become credible angels, advisors and board members after corporate life. Venture IQ lessons, deal debriefs and a track record of decisions build that credibility."])

d.add_heading("3. Market landscape",1)
para("SPV infrastructure is mature and priced per deal; nobody owns the corporate-professional investor experience. The table summarizes the main options.")
table([["Provider","What it does","Published price or scale"],
 ["AngelList","SPV formation and admin for syndicate leads",f"$8,000 setup + $2,000 blue sky, capped at 10% of raise; $80,000 minimum raise ([AngelList SPV pricing]({S['al']}); [AngelList help center]({S['alh']}))"],
 ["Sydecar","Automated SPV platform",f"2% of raise ($2,500 to $12,500) + $2,000 regulatory; no carry taken ([Sydecar pricing]({S['syd']}))"],
 ["Allocations","SPV administration",f"About $9,950 per SPV ([VC Beast comparison]({S['vcb']}))"],
 ["Carta","Fund and SPV administration, cap tables",f"9,000+ funds and SPVs, $220B+ assets ([AI Fintech Index]({S['cj']}))"],
 ["Juniper Square (Fay)","AI investor reporting and fund admin",f"Compared with Vessel, Carta, AngelList and Fundwave in [The GP Ledger]({S['gpl']})"],
 ["Alumni Ventures Syndicates","Deal-by-deal syndicate for alumni and professionals",f"$10,000 minimum, one to two deals a month ([Alumni Ventures]({S['av']}))"]],[1.3,2.2,3.0])
para("**Implication.** Rent the commodity rails (entity formation, banking, KYC, e-signature) where cheaper, and own the experience layer, the deal flow, the compliance logic for corporate employees, and the data the model learns from.")

d.add_heading("4. Rules that shape the product",1)
table([["Rule","What it requires","Product response"],
 ["Rule 506(c) verification",f"$200,000 individual or $1 million entity minimum plus written representations can satisfy verification ([SEC staff letter]({S['lw']}))","Commit flow offers a $200,000 self-certification path; smaller checks go through third-party verification"],
 ["Form D",f"File within 15 calendar days after first sale ([SEC Form D FAQ]({S['fd']}))","Compliance agent drafts Form D and state notices at first close; calendar tracks the deadline"],
 ["Qualifying venture capital fund",f"Up to $12 million and 250 holders; otherwise 100 ([Federal Register, Aug 30, 2024]({S['qv']}))","Allocation agent caps each series at both limits"],
 ["Proposed expansion",f"House bill would raise limits to $50 million and 500 investors ([Congressional Record, Dec 1, 2025]({S['hb']}))","Limits held in configuration so they change without code"],
 ["Exempt reporting adviser",f"Venture advisers may report rather than register ([SEC overview]({S['era']})); Form ADV within 60 days of relying on the exemption ([Form ADV instructions]({S['adv']}))","Adviser filing tracked as a launch prerequisite"]],[1.4,2.6,2.5])

d.add_heading("5. The investor experience",1)
para(f"The working demo has eight views. Try it at the [Inside Round app]({APP}).")
img("img/today.png",6.5,"Today: portfolio value, net TVPI (total value to paid-in), net IRR, DPI (cash returned to paid-in), daily newsfeed and the three decisions due today.")
bullets(["**Deal room.** One deal at a time with key terms, scorecard, traction, peer multiples, risks, and a take-home calculator that shows every line of math: SPV fee, carry, net proceeds and IRR.",
 "**Commit flow.** Four steps: amount, accreditation path, employer pre-clearance and e-signature.",
 "**Portfolio.** Holdings, marks, distributions, an exited position with escrow, and a simulated live comparables chart.",
 "**Ask.** Questions route through the expert model; the panel shows which experts fired and which tools ran.",
 "**Venture IQ.** Lessons, quizzes, badges, streaks and a member leaderboard."])
img("img/deals.png",6.5,"Deal room with the visible net-outcome math.")
img("img/mobile_deals.png",2.0,"Mobile layout of the deal room.")

d.add_heading("6. The automated back office",1)
img("img/architecture.png",6.4,"Architecture: one router, five agent lanes, one human approval gate.")
table([["Lane","Runs automatically","Waits for a person"],
 ["Investor relations","Daily digest, per-holder quarterly letters, question answering","Sending mass communications"],
 ["Bookkeeping and reporting","Wire matching, fee accruals, capital account statements, NAV marks","Mark changes above a threshold"],
 ["Compliance","Sanctions and PEP (politically exposed person) screening, holder limits, employer conflicts, pre-clearance drafts","Form D and state filings"],
 ["Fund administration","Allocations, capital calls, escrow tracking, K-1 data packages, waterfall math","Wires out"],
 ["Legal and documents","Subscription and operating agreements from term sheets, diffs against the term sheet","Counsel sign-off"]],[1.5,3.0,2.0])
img("img/autopilot.png",6.5,"Autopilot after a run: lane status, activity log, compliance calendar and the economics calculator.")

d.add_heading("7. The small language model and mixture of experts",1)
para("**What was built.** IR-MoE-6 reads a question as hashed word, word-pair and character features, a gate picks the two most relevant of six experts, and the experts vote on 24 intents (for example K-1 timing, employer conflicts, carry math). Each intent calls a deterministic tool, so numbers come from ledgers and documents, never from the model.")
table([["Measure","Result"],["Training data","4,944 synthetic questions; 480 held-out questions from phrasing templates never seen in training"],
 ["Intent accuracy, all experts","87.3%"],["Intent accuracy, served top-2","83.1%"],["Picked the right expert","84.2%"],
 ["Size","157,344 parameters; about 56,544 active per question; 212 KB int8 weights"],["Training time","About 10 seconds on a CPU"]],[2.2,4.3])
img("img/experts.png",6.0,"Weakest experts (bookkeeping, investor relations) need real member questions first.")
para("**Scaling path.**")
bullets([f"**Next: IR-MoE-6x1.5B.** Fine-tune six LoRA adapters on Qwen2.5-1.5B-Instruct, one per expert, from grounded examples written by a larger teacher model, then merge them with mergekit-moe using top-2 routing plus a shared base expert ([mergekit-moe documentation]({S['mk']})). About 7 billion parameters total and 3 billion active. Scripts are in the repo; training needs one 24 GB GPU and was not run here.",
 f"**Buy option.** Fine-tune Qwen3-30B-A3B, which has 30.5 billion total and 3.3 billion active parameters across 128 experts ([Qwen3-30B-A3B model card]({S['qw']})). A fully open alternative is OLMoE-1B-7B ([OLMoE paper]({S['ol']})).",
 "**Guardrails.** Every answer cites a document or ledger entry; employer-conflict questions always route to compliance; no personalized investment advice."])
para("**Honest limit.** Synthetic test data overstates real accuracy. Expect a drop on real member questions until the model is retrained on anonymized logs.")

d.add_heading("8. Economics and pricing",1)
img("img/costs.png",6.0,"Outsourced: about $12,000 per SPV plus one operations person per 15 deals at $140,000. Automated: $3,050 per deal pass-through (state fees, KYC and bank, counsel review) plus one operator per 60 deals at $160,000 and $60,000 for compute and software.")
para("**Revenue lines.** Three lines carry the business: a per-deal administration fee charged to the SPV, carried interest on each deal, and an optional membership. Two editions serve different buyers.")
table([["Edition","Buyer","Price (planning estimate)","Delivery cost","Gross margin"],
 ["Hosted (Inside Round brand)","Individual members","Free to join; Pro $1,200 a year; per-deal fee 1.5% of raise (minimum $6,000); 20% carry","About $3,050 per deal pass-through plus shared operations","About 50% on fees at $500k raises, higher at larger raises; carry is upside"],
 ["Private (white label)","Corporate alumni networks, executive clubs, family offices, syndicate leads","$60,000 a year license plus $3,000 per deal","About $18,000 a year hosting, model and support plus $900 per deal","About 70% at 20 deals"],
 ["Upsell","Both","Deal debrief reports, member diligence panels, secondary-transfer handling, K-1 concierge","Mostly automated","High"]],[1.1,1.4,1.8,1.3,1.0])
para("**Unit example.** A $1.5 million raise at 1.5% produces $22,500 in fees against about $3,050 in pass-through cost and a share of operator time, before any carry. At 60 deals a year with an average raise of $1 million, fees alone are about $900,000 against the modeled $403,000 backbone.")

d.add_heading("9. Risks and guardrails",1)
bullets(["**Broker-dealer exposure.** Transaction-based pay to anyone soliciting investors can require broker-dealer registration. Counsel must approve how the platform is paid.",
 "**Employer and insider risk.** Members must never use employer information. The conflict screen, pre-clearance draft and attestation in the commit flow are mandatory, not optional.",
 "**Gamification.** Points reward learning and diligence, never investing more or faster. No leaderboards by dollars invested.",
 "**Model error.** The router chooses tools; it never invents numbers, and low-confidence questions go to a person.",
 "**Data security.** Members' employer, holdings and KYC data need SOC 2-grade controls before launch."])

d.add_heading("10. Roadmap",1)
para("**Prerequisites not yet approved.** Securities counsel sign-off on structure and fee model; exempt reporting adviser filing; choice of SPV rails (rent from a provider versus own entity formation); first three real deals with company consent to share data. Timelines after these are TBD.")
table([["Phase","Scope","Exit test"],["Pilot","25 members, 3 deals on rented SPV rails, Ask and Autopilot in shadow mode","Every agent output matched by a person with no material errors"],
 ["Launch","Hosted edition, 506(c) marketing, Venture IQ, router retrained on real questions","Close time and cost per deal below the outsourced benchmark"],
 ["Scale","Private edition for two partner networks; IR-MoE-6x1.5B generative answers","70% private-edition margin; member repeat-investment rate"]],[1.0,3.3,2.2])

d.add_heading("11. Concrete actions",1)
bullets(["Review the demo with Chad and mark what to keep, cut or change.",
 "Engage securities counsel on the SPV structure, 506(c) marketing and the fee model.",
 "Pick SPV rails: request formal quotes from AngelList, Sydecar and Carta.",
 "Line up the first three deals and 25 pilot members; collect their questions to retrain the router.",
 "Approve a GPU budget to train the IR-MoE-6x1.5B experts from the scripts in the repo.",
 "Decide whether to publish the demo publicly or keep it private for Chad's review."],num=True)
d.save("Inside_Round_Blueprint.docx")
