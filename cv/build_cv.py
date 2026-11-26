from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
acc=HexColor('#1f3a5f')
H=ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=17,leading=20)
T=ParagraphStyle('t',fontName='Helvetica',fontSize=10.5,leading=13,textColor=acc)
C=ParagraphStyle('c',fontName='Helvetica',fontSize=8.8,leading=11.5)
S=ParagraphStyle('s',fontName='Helvetica-Bold',fontSize=10.5,leading=13,textColor=acc,spaceBefore=6,spaceAfter=2)
B=ParagraphStyle('b',fontName='Helvetica',fontSize=9,leading=11.6)
BL=ParagraphStyle('bl',parent=B,leftIndent=9,bulletIndent=0)
SB=ParagraphStyle('sb',fontName='Helvetica-Bold',fontSize=9.4,leading=12,spaceBefore=3)
def sec(t): return [Paragraph(t.upper(),S),HRFlowable(width='100%',thickness=0.6,color=acc,spaceAfter=3)]
def bl(t): return Paragraph(t,BL,bulletText='•')
st=[Paragraph('Saeed Zohoorian',H),Paragraph('Data Scientist | AI &amp; Machine Learning',T),Spacer(1,2),
Paragraph('Rome, Italy | +39 351 636 4082 | zns1992@gmail.com',C),
Paragraph('<link href="https://www.linkedin.com/in/saeed-zohoorian">linkedin.com/in/saeed-zohoorian</link> | <link href="https://github.com/saeedzns">github.com/saeedzns</link> | <link href="https://saeedzns.github.io">saeedzns.github.io</link>',C)]
st+=sec('Summary')+[Paragraph('Built and evaluated deep learning pipelines for object detection, transfer learning, and inference optimization through an MSc thesis in computer vision, achieving strong candidate-object recall and a 42% latency reduction with minimal accuracy loss. Complemented by an independent Bayesian statistical modeling project and a personal credit-default machine learning project. Brings one year of professional experience as a Data Analyst, applying Python and SQL to real business data, reporting, and automation.',B)]
st+=sec('Technical Skills')+[Paragraph('<b>Programming &amp; Data:</b> Python, SQL',B),Paragraph('<b>Machine Learning &amp; Deep Learning:</b> Machine Learning, Deep Learning, Computer Vision, Transfer Learning, PyTorch',B),Paragraph('<b>AI &amp; Generative AI:</b> LLMs, AI Agents',B),Paragraph('<b>Tools:</b> Power BI',B)]
st+=sec('Selected Technical Projects')+[Paragraph('Ego4D-LiteSTA — MSc Thesis, Computer Vision Pipeline',SB),
bl('Designed and implemented a modular three-track computer vision pipeline for egocentric short-term object interaction anticipation, achieving 67.8% Recall@6 on object proposal generation with a fine-tuned YOLOv8 detector.'),
bl('Compared an image-pretrained (ResNet18) backbone against a video-pretrained (VideoMAE) backbone in a controlled ablation, finding a 7.19% performance advantage for the image-pretrained backbone.'),
bl('Applied a training-free inference optimization (token pruning) to reduce model latency by 42% (40.7ms to 23.6ms) while retaining 99.9% of baseline accuracy.'),
Paragraph('RiskML Platform — Personal Project, Credit-Default Machine Learning',SB),
bl('Personal project comparing logistic regression and XGBoost credit-default models on the UCI Statlog German Credit dataset (ROC-AUC 0.7496 vs 0.7413), with scikit-learn pipelines, SHAP explanations, MLflow experiment tracking and a FastAPI scoring API.'),
Paragraph('Bayesian Ordinal Regression for Obesity Level Prediction',SB),
bl('Independently conducted a comparative Bayesian and Frequentist analysis of ordinal regression models on a 2,111-sample classification dataset, achieving 94.9% accuracy and the strongest documented calibration (Brier 0.0837) with the Bayesian model.')]
st+=sec('Professional Experience')+[Paragraph('Data Analyst — Allianz Trade in Italia',SB),Paragraph('<i>May 2023 – April 2024 | Rome, Italy</i>',B),
bl('Analyzed and queried business data using SQL, Python, and IBM Cognos Impromptu to support dashboard development and reporting.'),
bl('Developed reusable dashboards and automated recurring reporting processes using Power BI and VBA, substantially reducing manual reporting workload.')]
st+=sec('Education')+[Paragraph('<b>MSc, Data Science</b> — Sapienza Università di Roma (Sep 2020 – Jan 2026)',B),Paragraph('<b>BSc, Statistics</b> — Imam Khomeini International University (2010 – 2015)',B)]
st+=sec('Awards')+[Paragraph('Winner — Image Classification with Real World Data Distributions, Leonardo Labs / Sapienza (2022)',B)]
st+=sec('Languages')+[Paragraph('English — Professional working | Italian — Intermediate | Polish — Elementary | Persian — Native',B)]
SimpleDocTemplate('Saeed_Zohoorian_CV.pdf',pagesize=A4,leftMargin=16*mm,rightMargin=16*mm,topMargin=13*mm,bottomMargin=12*mm,title='Saeed Zohoorian CV',author='Saeed Zohoorian').build(st)
