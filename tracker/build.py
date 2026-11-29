import sys, json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import datetime
OUTFILE = sys.argv[1] if len(sys.argv)>1 else "Saeed_Position_Tracker.xlsx"
DATAFILE = sys.argv[2] if len(sys.argv)>2 else os.path.join(os.path.dirname(os.path.abspath(__file__)),"tracker_data.json")
_d = json.load(open(DATAFILE, encoding="utf-8"))
R, OUT = _d["rows"], _d["outreach"]
TODAY = datetime.date.today().isoformat()
HDR = ["Priority","Type","Organisation","Role / Position","City","Posted","Deadline","Link","Why it fits / notes","Work-permit / eligibility note","Status","First seen","Source"]
KEYS= ["priority","type","org","role","city","posted","deadline","url","fit","eligibility","status","first_seen","source"]
W   = [8,22,26,46,20,12,20,14,60,45,18,12,16]
hf=PatternFill("solid",fgColor="1F3A5F"); hfont=Font(bold=True,color="FFFFFF")
pf={"A":PatternFill("solid",fgColor="C6EFCE"),"B":PatternFill("solid",fgColor="FFF2CC"),"C":PatternFill("solid",fgColor="F2F2F2")}
thin=Side(style="thin",color="D9D9D9"); bd=Border(top=thin,bottom=thin,left=thin,right=thin)
typeorder={"Research position":1,"EngD (2-yr, salaried)":2,"Entry-level job":0,"Graduate programme":0,"Internship":1,"Traineeship / 1-2 yr programme":2,"Research programme (2-yr EngD)":2,"Traineeship (1 yr)":2,"Traineeship (5 months)":2,"Traineeship":2,"Research fellowship / PhD":3,"PhD (funded)":3,"PhD programme":3}
def sheet(wb,title,rows,order=None):
    ws=wb.create_sheet(title[:31]); ws.append(HDR)
    for c in ws[1]: c.fill=hf; c.font=hfont; c.alignment=Alignment(vertical="center",wrap_text=True)
    to=order or typeorder
    rows=sorted(rows,key=lambda r:(to.get(r["type"],9),r["priority"],r["org"]))
    for r in rows:
        ws.append([r[k] if k!="url" else "Open link" for k in KEYS])
        i=ws.max_row; c=ws.cell(i,8); c.hyperlink=r["url"]; c.font=Font(color="0563C1",underline="single")
        ws.cell(i,1).fill=pf.get(r["priority"],pf["C"]); ws.cell(i,1).alignment=Alignment(horizontal="center",vertical="top")
        for j in range(1,len(HDR)+1):
            cc=ws.cell(i,j); cc.border=bd
            if j!=1: cc.alignment=Alignment(wrap_text=True,vertical="top")
    for j,w in enumerate(W,1): ws.column_dimensions[get_column_letter(j)].width=w
    ws.freeze_panes="D2"; ws.auto_filter.ref=f"A1:{get_column_letter(len(HDR))}{ws.max_row}"
    return ws
wb=Workbook(); s=wb.active; s.title="Summary"
order=["Netherlands","Poland","Italy","Germany","Belgium","Other Europe","Europe-wide programmes"]
s["A1"]="Saeed Zohoorian - Position Tracker"; s["A1"].font=Font(bold=True,size=15,color="1F3A5F")
s["A2"]=f"Last updated: {TODAY}. Country priority: Netherlands > Poland > Italy > others. Type priority: entry-level > internship > 1-2 yr research programme > funded PhD."
s["A3"]="Priority: A = apply first (strong fit), B = worth applying / verify details, C = low fit or likely closed. Status 'CV READY' = a tailored CV is already in Drive > Saeed_Job_Search > Applications."
s["A4"]="Indeed links are short redirect links to the original posting. 'Verify' means the deadline or URL came from search snippets, so confirm on the official page."
s.append([]); s.append(["Sheet","Rows","Priority A","New today"])
for c in s[6]: c.fill=hf; c.font=hfont
for name in order:
    rows=[r for r in R if r["country"]==name]
    s.append([name,len(rows),sum(r["priority"]=="A" for r in rows),sum(r["first_seen"]==TODAY for r in rows)])
_nl=[r for r in R if r["country"]=="Netherlands" and any(k in r["type"].lower() for k in ("phd","engd","research"))]
s.append(["NL Research (PhD-EngD)",len(_nl),sum(r["priority"]=="A" for r in _nl),sum(r["first_seen"]==TODAY for r in _nl)])
s.append(["Cold outreach",len(OUT),"",""])
s.column_dimensions["A"].width=28; 
for col in "BCD": s.column_dimensions[col].width=12
for a in ("A2","A3","A4"): s[a].alignment=Alignment(wrap_text=False)
RESEARCH_KEYS=("phd","engd","research")
is_nl_research=lambda r: r["country"]=="Netherlands" and any(k in r["type"].lower() for k in RESEARCH_KEYS)
RORDER={"PhD (funded)":0,"PhD programme":0,"EngD (2-yr, salaried)":1,"Research programme (2-yr EngD)":1,"Research position":2,"Research fellowship / PhD":2}
nlr=sheet(wb,"NL Research (PhD-EngD)",[r for r in R if is_nl_research(r)],RORDER)
wb.move_sheet(nlr, offset=-(len(wb.sheetnames)-2))
for name in order: sheet(wb,name,[r for r in R if r["country"]==name])
ws=wb.create_sheet("Cold outreach")
H2=["Type","Name","Organisation","Country","Email","Email verified?","Why this contact","What to ask","Gmail draft","Link","Stored on","Subject","Email text (stored before drafting)"]
ws.append(H2)
for c in ws[1]: c.fill=hf; c.font=hfont
for o in OUT:
    ws.append([o["kind"],o["name"],o["org"],o["country"],o["email"] or "-",o["verified"],o["why"],o["ask"],o.get("draft","PENDING - not drafted yet"),"Open" if o.get("url") else "",o.get("date_stored",""),o.get("subject",""),o.get("body","")])
    if o.get("url"):
        c=ws.cell(ws.max_row,10); c.hyperlink=o["url"]; c.font=Font(color="0563C1",underline="single")
    for j in range(1,len(H2)+1): ws.cell(ws.max_row,j).alignment=Alignment(wrap_text=True,vertical="top")
for j,w in enumerate([10,26,32,12,34,34,55,26,22,10,12,45,90],1): ws.column_dimensions[get_column_letter(j)].width=w
ws.freeze_panes="C2"
wb.save(OUTFILE); print("saved",OUTFILE,len(R),"rows")
