const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,AlignmentType,Header,Footer,PageNumber,LevelFormat,BorderStyle,Table,TableRow,TableCell,WidthType,ShadingType,TabStopType}=require('docx');
const NAVY="1E3870",GOLD="C9A227",F="Calibri";
// text with [placeholders] highlighted
function runs(t,opts={}){const out=[];t.split(/(\[[^\]]+\]|\*\*[^*]+\*\*)/).forEach(s=>{if(!s)return;
 if(s.startsWith('['))out.push(new TextRun({text:s,font:F,size:22,highlight:"yellow",...opts}));
 else if(s.startsWith('**'))out.push(new TextRun({text:s.slice(2,-2),font:F,size:22,bold:true,...opts}));
 else out.push(new TextRun({text:s,font:F,size:22,...opts}));});return out;}
const P=(t,o={})=>new Paragraph({children:runs(t),spacing:{after:120,line:276},alignment:AlignmentType.JUSTIFIED,...o});
const H=(n,t)=>new Paragraph({keepNext:true,spacing:{before:200,after:80},children:[new TextRun({text:`${n}.  ${t}`,font:F,size:22,bold:true,color:NAVY})]});
let INST=1;const L=(t)=>new Paragraph({numbering:{reference:"alpha",level:0,instance:INST},children:runs(t),spacing:{after:80,line:276},alignment:AlignmentType.JUSTIFIED});
const body=[];
body.push(new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:60},children:[new TextRun({text:"MUTUAL NONDISCLOSURE AGREEMENT",font:F,size:32,bold:true,color:NAVY})]}));
body.push(new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:240},border:{bottom:{style:BorderStyle.SINGLE,size:12,color:GOLD,space:6}},children:[new TextRun({text:"Executive AI Chief of Staff™ Engagement",font:F,size:22,italics:true,color:NAVY})]}));
body.push(P('This Mutual Nondisclosure Agreement (the "Agreement") is entered into as of [EFFECTIVE DATE] (the "Effective Date") between **Precision Growth Advisors, LLC**, a [North Carolina] limited liability company ("PGA"), and [COMPANY LEGAL NAME], a [STATE] [ENTITY TYPE] (the "Company"). PGA and the Company are each a "Party." A Party disclosing Confidential Information is the "Discloser," and a Party receiving it is the "Recipient."'));
body.push(H(1,"Purpose"));
body.push(P('The Parties wish to evaluate and, if they choose, carry out an engagement in which PGA designs, configures and supports an AI-based executive chief of staff for the Company, including any review of that service by the Company\'s IT, security or legal teams (the "Purpose").'));
body.push(H(2,"Confidential Information"));
body.push(P('"Confidential Information" means all non-public information disclosed by or for a Party, in any form (written, oral, electronic, visual, or by demonstration or screen share), that is marked confidential or that a reasonable person would understand to be confidential. It includes:'));
body.push(L('**PGA Materials:** PGA\'s Executive AI Chief of Staff™ methodology and all related materials, including instructions, prompts, configuration files, playbooks, operating models, onboarding interviews and questionnaires, setup files, templates, checklists, scripts, tools, workflows, documentation, know-how and pricing, and any copies or derivatives of them, whether disclosed before or after the Effective Date and whether shown in a demonstration or deployed in the Company\'s accounts or systems; and'));
body.push(L('**Company Information:** the Company\'s business, financial, customer, employee and technical information, and the content of any email, calendars, files and other data that PGA accesses for the Purpose.'));
body.push(H(3,"Exclusions"));
body.push(P('Confidential Information does not include information that the Recipient can show (a) is or becomes public through no fault of the Recipient; (b) was known to the Recipient without a duty of confidentiality before receiving it from the Discloser; (c) is received from a third party without a duty of confidentiality; or (d) is independently developed by the Recipient without use of the Discloser\'s Confidential Information.'));
body.push(H(4,"Obligations of the Recipient"));
body.push(P('The Recipient will (a) use the Discloser\'s Confidential Information only for the Purpose; (b) protect it with at least the same care it uses for its own similar information, and no less than reasonable care; and (c) disclose it only to its employees, contractors and professional advisors (including IT and security reviewers, attorneys and accountants) who need to know it for the Purpose and are bound by confidentiality obligations at least as protective as this Agreement ("Representatives"). The Recipient is responsible for any breach of this Agreement by its Representatives.'));
body.push(H(5,"Additional Protections for PGA Materials"));
INST=2;body.push(P('The Company will not, and will not permit anyone else to:'));
body.push(L('copy, reproduce or distribute the PGA Materials, except as needed for the Purpose or as permitted in a written services agreement between the Parties;'));
body.push(L('modify, adapt, translate or create derivative works of the PGA Materials, except as part of PGA-supported use of the service;'));
body.push(L('use the PGA Materials to develop, configure, train or offer any product or service for anyone other than the Company, or to compete with PGA;'));
body.push(L('reverse engineer, extract or attempt to derive the PGA Materials, including by prompting a deployed AI system to reveal its instructions, except as needed for the Purpose; or'));
body.push(L('share the PGA Materials with any third-party consultant, vendor or service provider that offers similar services.'));
body.push(P('PGA Materials deployed within the Company\'s accounts, repositories or systems remain PGA\'s Confidential Information and property, and may be used only during and as permitted by the Parties\' services agreement.'));
body.push(H(6,"Protection of Company Information"));
body.push(P('PGA will access the Company\'s systems only as the Company authorizes, will use Company Information only for the Purpose, will not use Company Information to train AI models or to serve any other client, and will end its access to the Company\'s systems when the engagement ends or the Company asks.'));
body.push(H(7,"Ownership; No License"));
body.push(P('All Confidential Information remains the property of the Discloser. Except for the limited right to use Confidential Information for the Purpose, nothing in this Agreement grants the Recipient any license or other right in the Discloser\'s Confidential Information, patents, copyrights, trade secrets or trademarks.'));
body.push(H(8,"Required Disclosure"));
body.push(P('If the Recipient is required by law, regulation or court order to disclose Confidential Information, it will (where legally permitted) give the Discloser prompt written notice, reasonably cooperate with any effort to obtain protective treatment, and disclose only the portion legally required.'));
body.push(H(9,"Return or Destruction"));
body.push(P('On the Discloser\'s written request, or when the Purpose ends, the Recipient will promptly return or destroy the Discloser\'s Confidential Information and, on request, confirm this in writing. The Recipient may keep copies that it must retain by law or that exist in routine backups, and those copies remain subject to this Agreement. When the Parties\' services agreement ends, the Company will delete PGA Materials deployed in its systems unless that agreement provides otherwise.'));
body.push(H(10,"Term"));
body.push(P('This Agreement covers disclosures made during the [two (2)] years following the Effective Date. Either Party may end it for future disclosures with thirty (30) days\' written notice. The Recipient\'s obligations continue for [three (3)] years after the Agreement ends, and for trade secrets, for as long as they remain trade secrets under applicable law.'));
body.push(H(11,"No Warranty; No Further Obligation"));
body.push(P('Confidential Information is provided "AS IS," without any warranty. Neither Party is obligated to enter into any further agreement or engagement.'));
body.push(H(12,"Remedies"));
body.push(P('Unauthorized use or disclosure of Confidential Information may cause the Discloser irreparable harm for which money damages are inadequate. The Discloser may seek injunctive or other equitable relief, without posting a bond, in addition to any other remedies available.'));
body.push(H(13,"Defend Trade Secrets Act Notice"));
body.push(P('Under 18 U.S.C. § 1833(b), an individual will not be held criminally or civilly liable under any federal or state trade secret law for disclosing a trade secret (a) in confidence to a government official or an attorney solely for the purpose of reporting or investigating a suspected violation of law, or (b) in a complaint or other document filed under seal in a lawsuit or other proceeding.'));
body.push(H(14,"General"));
body.push(P('This Agreement is governed by the laws of the State of [North Carolina], without regard to its conflict-of-laws rules, and the Parties consent to the exclusive jurisdiction of the state and federal courts located in [COUNTY] County, [North Carolina]. This Agreement is the Parties\' entire agreement on its subject and may be amended or waived only in a writing signed by both Parties. If a later services agreement between the Parties addresses the PGA Materials, that agreement controls on those points. Neither Party may assign this Agreement without the other\'s written consent, except to a successor in a merger or sale of substantially all of its business. If any provision is unenforceable, the rest remains in effect. A failure to enforce any provision is not a waiver. This Agreement may be signed in counterparts and by electronic signature, each of which is an original.'));
body.push(new Paragraph({keepNext:true,spacing:{before:240,after:120},children:[new TextRun({text:"The Parties have signed this Agreement as of the Effective Date.",font:F,size:22})]}));
// signature table
const cellW=4680;const bd={style:BorderStyle.NONE,size:0,color:"FFFFFF"};const borders={top:bd,bottom:bd,left:bd,right:bd};
function sigCell(title,lines){const kids=[new Paragraph({keepNext:true,spacing:{after:200},children:[new TextRun({text:title,font:F,size:22,bold:true,color:NAVY})]})];
 lines.forEach(l=>kids.push(new Paragraph({keepNext:true,spacing:{after:160},children:runs(l)})));
 return new TableCell({width:{size:cellW,type:WidthType.DXA},borders,margins:{top:60,bottom:60,left:80,right:200},children:kids});}
body.push(new Table({width:{size:cellW*2,type:WidthType.DXA},columnWidths:[cellW,cellW],rows:[new TableRow({cantSplit:true,children:[
 sigCell("PRECISION GROWTH ADVISORS, LLC",["By: ______________________________","Name: David Winkle","Title: Founder and Principal Advisor","Date: ____________________","Email: dave@precisiongrowthadv.com"]),
 sigCell("[COMPANY LEGAL NAME]",["By: ______________________________","Name: [NAME]","Title: [TITLE]","Date: ____________________","Email: [EMAIL]"])]})]}));
const doc=new Document({
 styles:{default:{document:{run:{font:F,size:22}}}},
 numbering:{config:[{reference:"alpha",levels:[{level:0,format:LevelFormat.LOWER_LETTER,text:"(%1)",alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:720,hanging:360}}}}]}]},
 sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:1296,bottom:1152,left:1296,right:1296}}},
  headers:{default:new Header({children:[new Paragraph({alignment:AlignmentType.LEFT,children:[new TextRun({text:"PRECISION GROWTH ADVISORS, LLC",font:F,size:18,bold:true,color:NAVY}),new TextRun({text:"\tConfidential",font:F,size:18,italics:true,color:"6B7488"})],tabStops:[{type:TabStopType.RIGHT,position:9648}]})]})},
  footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:"PGA Mutual NDA (AI Chief of Staff) v1.0  ·  Page ",font:F,size:16,color:"6B7488"}),new TextRun({children:[PageNumber.CURRENT],font:F,size:16,color:"6B7488"}),new TextRun({text:" of ",font:F,size:16,color:"6B7488"}),new TextRun({children:[PageNumber.TOTAL_PAGES],font:F,size:16,color:"6B7488"})]})]})},
  children:body}]});
Packer.toBuffer(doc).then(b=>fs.writeFileSync(process.argv[2],b));
