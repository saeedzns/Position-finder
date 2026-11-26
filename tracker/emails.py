SIG = "Kind regards,\nSaeed Zohoorian\nRome, Italy | +39 351 636 4082 | zns1992@gmail.com\nLinkedIn: linkedin.com/in/saeed-zohoorian | GitHub: github.com/saeedzns | Portfolio: saeedzns.github.io"
THESIS = ("I recently completed my MSc in Data Science at Sapienza University of Rome (January 2026). My thesis, Ego4D-LiteSTA, "
 "is a lightweight, reproducible pipeline for short-term object interaction anticipation in egocentric video (Ego4D-STA). It uses a "
 "fine-tuned YOLOv8 candidate-proposal stage (67.8% Recall@6), a transformer fusion head with a controlled ResNet18 vs. VideoMAE "
 "backbone ablation, and training-free token pruning that reduced latency by 42% (40.7 ms to 23.6 ms) while retaining 99.9% of accuracy. "
 "The code is public at github.com/saeedzns/Ego4d-LiteSTA.")
BACK = ("I also hold a BSc in Statistics, completed an independent Bayesian ordinal-regression project (JAGS/brms), and worked for one year "
 "as a Data Analyst at Allianz Trade in Rome (Python, SQL, Power BI, reporting automation).")
ELIG = {
 "Netherlands": "I currently live in Rome with an Italian residence permit, and as a Sapienza graduate I am eligible for the Dutch orientation-year (zoekjaar) residence permit.",
 "Italy": "I live in Rome and hold an Italian residence permit that allows me to work.",
 "Poland": "I currently live in Rome and am open to relocating to Poland for the right position.",
}
WHY = {
 "Dr. Hazel Doughty": "Your work on fine-grained and detailed video understanding is very close to what I enjoyed most in my thesis: telling apart visually similar objects and actions in egocentric footage, which was one of the main failure modes in my error analysis.",
 "Prof. Cees Snoek": "Your lab's research on understanding video and images with deep learning and foundation models is the direction I want to take my thesis work in, especially how well pretrained backbones transfer to video tasks.",
 "Dr. Ronald Poppe": "Your research on the computational analysis of human behaviour and interactions in video relates directly to my thesis, which anticipates how a person will interact with objects before the contact happens.",
 "Prof. Tomasz Trzciński": "Your group's work on efficient machine learning and conditional computation for computer vision connects closely with the efficiency side of my thesis, where I studied the accuracy-latency trade-off of token pruning.",
 "Prof. Giovanni Maria Farinella": "Your group's research on egocentric vision is closely tied to the problem my thesis addresses, and IPLab is one of the places I would most like to continue this line of work.",
 "Prof. Antonino Furnari": "Your research on anticipating human actions and interactions from an egocentric perspective is exactly the problem my thesis addresses, and I would very much like to keep working on it in your group.",
 "Prof. Tatiana Tommasi": "Your work on egocentric vision, including the recent IJCV survey of the field, is closely related to my thesis on short-term anticipation, and I would be very interested in contributing to the research at VANDAL.",
 "Prof. Fabio Galasso": "As a Sapienza graduate, I am very interested in the perception research at PINlab, and anticipating what happens next is exactly the problem my thesis addresses.",
}
def prof_email(o):
    first = o["name"]
    sal = "Dear " + first.split(" ",1)[0].replace("Prof.","Professor").replace("Dr.","Dr") + " " + first.split()[-1] + ","
    if first.startswith("Prof."): sal = "Dear Professor " + first.split()[-1] + ","
    else: sal = "Dear Dr " + first.split()[-1] + ","
    ask = ("I am writing to ask whether you have, or expect to have, an opening in your group for a PhD student or a research assistant / "
           "junior researcher, and how best to apply.")
    if o["country"]=="Italy":
        ask = ("I am writing to ask whether you have, or expect to have, an opening in your group for a PhD student, a research fellowship "
               "(assegno di ricerca) or a research assistant position, and how best to apply.")
    body = "\n\n".join([sal, THESIS, WHY[first], BACK, ask, ELIG[o["country"]],
        "I have attached my CV. I would be grateful for any guidance, even if there is no opening at the moment.", SIG])
    subj = "Prospective PhD / research applicant - egocentric video anticipation (MSc Data Science, Sapienza)"
    return subj, body
def company_email(o):
    body = "\n\n".join(["Dear " + o["org"] + " recruiting team,",
     "I would like to ask whether you have, or expect to have, an opening for a " + o["ask"] + ".",
     THESIS, BACK, ELIG[o["country"]],
     "I have attached my CV and would be happy to talk about how I could contribute to your team.", SIG])
    subj = "Open application - " + o["ask"][0].upper() + o["ask"][1:] + " (MSc Data Science, computer vision)"
    return subj, body
