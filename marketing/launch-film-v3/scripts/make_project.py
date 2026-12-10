"""Builds the sample final-year project used on screen in the launch film (a fictional student)."""
import sys
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

TITLE = "ADOPTION OF MOBILE MONEY SERVICES AMONG MARKET TRADERS IN BODIJA MARKET, IBADAN, OYO STATE"

FRONT = [
    ("c", TITLE),
    ("c", "BY"),
    ("c", "ADEYEMI, Damilola Oluwaseun"),
    ("c", "Matric No: BFN/19/0457"),
    ("c", "A PROJECT SUBMITTED TO THE DEPARTMENT OF BANKING AND FINANCE, FACULTY OF MANAGEMENT SCIENCES, IN PARTIAL FULFILMENT OF THE REQUIREMENTS FOR THE AWARD OF THE BACHELOR OF SCIENCE (B.Sc.) DEGREE IN BANKING AND FINANCE"),
    ("c", "SUPERVISOR: DR. (MRS.) F. A. OLADEJO"),
    ("c", "OCTOBER, 2026"),
    ("h", "ABSTRACT"),
    ("p", "This study examined the adoption of mobile money services among market traders in Bodija Market, Ibadan. Its objectives were to determine the extent of use of mobile money among traders, to identify the factors that influence adoption, and to examine the challenges traders face when using the services. A descriptive survey design was adopted. A sample of 150 traders was selected through purposive sampling, and data were collected with a structured questionnaire. Of the 150 questionnaires administered, 138 were correctly completed and returned, a response rate of 92 percent. Data were analysed with frequencies, percentages and the Chi-square test of independence at the 0.05 level of significance. The study found that 71 percent of traders used mobile money at least once a day, that perceived ease of use and trust in the agent network significantly influenced adoption, and that network failure and transaction charges were the major challenges. The study recommends that operators reduce charges on small transactions and improve service reliability during peak market hours."),
    ("h", "TABLE OF CONTENTS"),
    ("p", "Chapter One: Introduction"),
    ("p", "Chapter Two: Literature Review"),
    ("p", "Chapter Three: Research Methodology"),
    ("p", "Chapter Four: Data Presentation, Analysis and Discussion of Findings"),
    ("p", "Chapter Five: Summary, Conclusion and Recommendations"),
]

CHAPTERS = [
    ("CHAPTER ONE", "INTRODUCTION", [
        ("1.1 Background to the Study", [
            "Cash has long dominated trade in Nigerian open markets. Traders in markets such as Bodija in Ibadan receive and make thousands of small payments every day, and for many years almost all of these payments were made in cash. Cash is familiar and immediate, but it carries real costs: the risk of theft, the time spent counting and banking takings, the difficulty of giving change, and the absence of any record that could support a loan application.",
            "Mobile money is a financial service that allows a person to store value, send and receive payments, and pay bills using a mobile phone, usually through a network of agents who convert cash to electronic value and back. In Nigeria, the Central Bank of Nigeria licensed mobile money operators from 2011 and later allowed payment service banks to operate, with the explicit goal of extending financial services to people who are underserved by conventional banks. Small traders are one of the groups this policy was designed to reach.",
            "The cash scarcity that followed the naira redesign policy of 2023 pushed many traders towards electronic payments almost overnight. Some of them continued to use these services after cash became available again; others returned to cash. This uneven pattern raises the question this study sets out to answer: what determines whether a market trader adopts mobile money and keeps using it?",
        ]),
        ("1.2 Statement of the Problem", [
            "Although mobile money agents are now visible in almost every Nigerian market, the level of adoption among traders remains uneven and poorly documented. Much of the existing research has studied salaried workers, students or rural farmers, and has relied on national survey data that cannot show how adoption works in a specific trading environment. Traders in large urban markets face particular conditions: very high transaction volumes, small transaction values, unreliable network coverage during peak hours, and customers with different payment preferences.",
            "Without evidence from these markets, operators and regulators risk designing products and charges that do not suit the people they are meant to serve. This study addresses that gap by examining adoption among traders in Bodija Market, one of the largest food markets in south-western Nigeria.",
        ]),
        ("1.3 Objectives of the Study", [
            "The main objective of this study is to examine the adoption of mobile money services among market traders in Bodija Market, Ibadan. The specific objectives are to:",
            "i. determine the extent of use of mobile money services among traders in Bodija Market;",
            "ii. identify the factors that influence the adoption of mobile money services among the traders; and",
            "iii. examine the challenges traders face in using mobile money services.",
        ]),
        ("1.4 Research Questions", [
            "i. To what extent do traders in Bodija Market use mobile money services?",
            "ii. What factors influence the adoption of mobile money services among the traders?",
            "iii. What challenges do traders face in using mobile money services?",
        ]),
        ("1.5 Research Hypothesis", [
            "H0: There is no significant relationship between perceived ease of use and the adoption of mobile money services among traders in Bodija Market.",
            "H1: There is a significant relationship between perceived ease of use and the adoption of mobile money services among traders in Bodija Market.",
        ]),
        ("1.6 Significance of the Study", [
            "The findings will help mobile money operators and payment service banks to design charges and services that suit high-volume, low-value trade. They will help the Central Bank of Nigeria to assess the progress of its financial inclusion strategy in urban markets, and they will add evidence from a Nigerian market setting to the literature on technology adoption.",
        ]),
        ("1.7 Scope and Limitations of the Study", [
            "The study covers traders with permanent stalls in Bodija Market, Ibadan, and examines their use of mobile money between January and August 2026. It does not cover hawkers without a fixed stall, and it does not examine bank transfers made through conventional banking applications. The main limitations were the limited time available for fieldwork during market hours and the reluctance of some traders to disclose their daily transaction values.",
        ]),
    ]),
    ("CHAPTER TWO", "LITERATURE REVIEW", [
        ("2.1 Conceptual Review", [
            "Mobile money refers to financial services delivered through a mobile phone that allow users to store, send and receive money without necessarily holding a bank account. The service depends on three parts: the operator who issues the electronic value, the agents who exchange cash for electronic value, and the users themselves. Financial inclusion is the access of individuals and businesses to useful and affordable financial services, delivered in a responsible and sustainable way.",
            "Adoption, in this study, means that a trader has registered for a mobile money service and uses it to receive or make business payments at least once a week. This definition separates genuine adopters from traders who opened an account but no longer use it.",
        ]),
        ("2.2 Theoretical Framework", [
            "This study is anchored on the Technology Acceptance Model (TAM) proposed by Davis (1989). The model holds that a person's intention to use a technology is shaped mainly by two beliefs: perceived usefulness, the degree to which the person believes the technology will improve their performance, and perceived ease of use, the degree to which the person believes using it will be free of effort. The model was chosen because it explains individual decisions to adopt a new technology, which is the decision each trader makes, and because its constructs can be measured directly with a questionnaire.",
            "The Diffusion of Innovation theory of Rogers (2003) was also reviewed. It explains how an innovation spreads through a social system over time, and it supports the role of trust and observation of other traders. It was used to interpret the findings on trust in agents rather than as the main framework.",
        ]),
        ("2.3 Empirical Review", [
            "Jack and Suri (2014) found that access to M-Pesa in Kenya allowed households to absorb income shocks without reducing consumption. Adebayo and Ogunleye (2021) studied traders in Lagos and found that transaction charges were the strongest reason for not using mobile money. Okafor (2022) reported that trust in agents and the availability of cash at agent points were significant predictors of continued use among small businesses in Enugu. Bello and Hassan (2023) observed that the 2023 cash scarcity sharply increased electronic payments in northern markets, but that a large share of new users returned to cash within six months.",
            "The reviewed studies show that ease of use, cost and trust matter, but very few of them examined traders inside one large urban market, and none focused on Bodija. This is the gap the present study fills.",
        ]),
    ]),
    ("CHAPTER THREE", "RESEARCH METHODOLOGY", [
        ("3.1 Research Design", [
            "This study adopted a descriptive survey design. The design was chosen because the study aimed to describe the extent of use of mobile money among traders and the factors associated with it, as they exist, without manipulating any variable. A survey allowed data to be collected from a large number of traders within a short period of fieldwork.",
        ]),
        ("3.2 Area of the Study", [
            "The study was carried out in Bodija Market, Ibadan North Local Government Area, Oyo State. Bodija is one of the largest foodstuff markets in south-western Nigeria and has well over two thousand traders, including dealers in grains, yams, pepper, livestock and provisions.",
        ]),
        ("3.3 Population of the Study", [
            "The population consisted of traders who operate permanent stalls in Bodija Market. Records from the market association put the number of registered permanent stall holders at 2,140 at the time of the study.",
        ]),
        ("3.4 Sample Size and Sampling Technique", [
            "A sample of 150 traders was used for the study. The purposive sampling technique was adopted. Purposive sampling was chosen because the study required respondents who met specific criteria: a trader had to operate a permanent stall in the market and had to have used a mobile money service for business at least once in the six months before the study. Only traders who met these criteria could provide informed answers about the use, benefits and challenges of mobile money, so a random sample of all traders would have included many people who had never used the service.",
            "Traders were selected across the main sections of the market (grains, tubers, pepper and vegetables, provisions and livestock) so that the sample reflected the variety of trade in Bodija.",
        ]),
        ("3.5 Instrument for Data Collection", [
            "A structured questionnaire titled the Mobile Money Adoption Questionnaire (MMAQ) was used. Section A collected demographic information. Section B measured the extent of use. Section C measured the factors influencing adoption, including perceived ease of use, perceived usefulness, trust in agents and transaction cost, on a four-point Likert scale. Section D measured the challenges faced by traders.",
        ]),
        ("3.6 Validity and Reliability of the Instrument", [
            "The questionnaire was reviewed by the project supervisor and two lecturers in the Department of Banking and Finance for face and content validity. A pilot test with 20 traders in Oje Market, Ibadan, gave a Cronbach's alpha of 0.81, which shows that the instrument was reliable.",
        ]),
        ("3.7 Method of Data Analysis", [
            "Data were analysed with frequencies, percentages and mean scores to answer the research questions. The hypothesis was tested with the Chi-square test of independence at the 0.05 level of significance, using SPSS version 27.",
        ]),
    ]),
    ("CHAPTER FOUR", "DATA PRESENTATION, ANALYSIS AND DISCUSSION OF FINDINGS", [
        ("4.1 Response Rate", [
            "One hundred and fifty questionnaires were administered and 138 were correctly completed and returned, a response rate of 92 percent. All analysis is based on the 138 returned questionnaires.",
        ]),
        ("4.2 Demographic Characteristics of Respondents", [
            "Of the 138 respondents, 61.6 percent were female and 38.4 percent were male. Most respondents (54.3 percent) were aged between 30 and 49 years. In terms of education, 47.1 percent had completed secondary school, 29.7 percent held an OND or NCE, and 15.2 percent held a first degree.",
        ]),
        ("4.3 Extent of Use of Mobile Money (Research Question One)", [
            "The results show that 71.0 percent of the traders used mobile money at least once a day, 19.6 percent used it several times a week, and 9.4 percent used it once a week. Receiving payment from customers was the most common use (88.4 percent), followed by paying suppliers (56.5 percent) and buying airtime and data (49.3 percent).",
        ]),
        ("4.4 Factors Influencing Adoption (Research Question Two)", [
            "Perceived ease of use had the highest mean score (3.42 on a four-point scale), followed by trust in the agent network (3.18) and perceived usefulness (3.11). Transaction cost had the lowest mean (2.21), which shows that traders saw charges as a factor working against adoption rather than for it.",
        ]),
        ("4.5 Challenges Faced by Traders (Research Question Three)", [
            "Network failure during peak market hours was the most reported challenge (81.2 percent), followed by transaction charges on small payments (67.4 percent), delayed reversal of failed transactions (52.9 percent) and fear of fraud (38.4 percent).",
        ]),
        ("4.6 Test of Hypothesis", [
            "The Chi-square test of independence gave a calculated value of 21.47 against a critical value of 9.49 at four degrees of freedom and the 0.05 level of significance (p = 0.000). The null hypothesis was therefore rejected. There is a significant relationship between perceived ease of use and the adoption of mobile money services among traders in Bodija Market.",
        ]),
        ("4.7 Discussion of Findings", [
            "The high daily use of mobile money agrees with Bello and Hassan (2023), who reported a lasting rise in electronic payments after the 2023 cash scarcity. The importance of ease of use supports the Technology Acceptance Model, and the role of trust agrees with Okafor (2022). The finding that charges discourage use agrees with Adebayo and Ogunleye (2021) and is especially important in a market where most transactions are small.",
        ]),
    ]),
    ("CHAPTER FIVE", "SUMMARY, CONCLUSION AND RECOMMENDATIONS", [
        ("5.1 Summary of Findings", [
            "The study found that mobile money is now used daily by most traders in Bodija Market, mainly to receive payments from customers. Perceived ease of use, trust in agents and perceived usefulness encourage adoption, while transaction charges discourage it. Network failure during peak hours and charges on small payments were the main challenges, and the hypothesis test confirmed a significant relationship between perceived ease of use and adoption.",
        ]),
        ("5.2 Conclusion", [
            "Mobile money has become part of daily trade in Bodija Market, but its benefits are limited by unreliable service at the busiest times and by charges that weigh heavily on small payments. Traders adopt the service when it is easy to use and when they trust the agents around them.",
        ]),
        ("5.3 Recommendations", [
            "i. Operators should reduce or remove charges on small payments so that low-value trade is not penalised.",
            "ii. Telecommunication providers and operators should strengthen network capacity in large markets during peak trading hours.",
            "iii. Operators should shorten the time taken to reverse failed transactions and communicate clearly with traders when failures occur.",
            "iv. Market associations should work with operators to train traders on fraud prevention.",
        ]),
        ("5.4 Contribution to Knowledge", [
            "The study provides evidence on mobile money adoption from inside a large Nigerian urban market and confirms that the Technology Acceptance Model explains adoption among traders.",
        ]),
        ("5.5 Suggestions for Further Studies", [
            "Further studies could compare adoption across several markets, include hawkers without permanent stalls, and examine whether mobile money records improve traders' access to credit.",
        ]),
    ]),
]

REFS = [
    "Adebayo, K., & Ogunleye, T. (2021). Mobile money usage among small traders in Lagos. Journal of Banking and Finance Studies, 9(2), 44-59.",
    "Bello, A., & Hassan, M. (2023). Cash scarcity and the adoption of electronic payments in northern Nigerian markets. African Journal of Economic Policy, 30(1), 101-118.",
    "Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. MIS Quarterly, 13(3), 319-340.",
    "Jack, W., & Suri, T. (2014). Risk sharing and transactions costs: Evidence from Kenya's mobile money revolution. American Economic Review, 104(1), 183-223.",
    "Okafor, C. (2022). Trust, agent networks and continued use of mobile money among small businesses in Enugu. Nigerian Journal of Management Sciences, 14(3), 77-92.",
    "Rogers, E. M. (2003). Diffusion of innovations (5th ed.). Free Press.",
]

doc = Document()
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
for kind, text in FRONT:
    if kind == "h":
        doc.add_page_break(); p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        p = doc.add_paragraph(text)
        if kind == "c":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for num, name, sections in CHAPTERS:
    doc.add_page_break()
    for line in (num, name):
        p = doc.add_paragraph(); r = p.add_run(line); r.bold = True; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for head, paras in sections:
        p = doc.add_paragraph(); p.add_run(head).bold = True
        for t in paras:
            doc.add_paragraph(t)
doc.add_page_break()
p = doc.add_paragraph(); p.add_run("REFERENCES").bold = True
for r in REFS:
    doc.add_paragraph(r)
out = sys.argv[1]
doc.save(out)
words = sum(len(t.split()) for _, _, s in CHAPTERS for _, ps in s for t in ps)
per = [sum(len(t.split()) for _, ps in s for t in ps) for _, _, s in CHAPTERS]
print(out, "chapter words:", per, "total", words)
