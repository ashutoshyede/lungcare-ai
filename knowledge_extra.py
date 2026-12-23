"""Extra knowledge entries (added in Batch 2). Each entry is written in simple words from the sources named,
no doses and no treatment advice. English keywords + Hinglish + Hindi (Devanagari) help search find them."""

KB_EXTRA = [
    {
        "title": "Chemotherapy: common side effects and when to call the doctor",
        "keywords": "chemotherapy chemo side effects hair loss nausea vomiting fatigue infection fever bruising bleeding "
                    "kamzori ulti baal girna chemo ke side effects "
                    "कीमोथेरेपी साइड इफेक्ट बाल झड़ना उल्टी मतली थकान बुखार संक्रमण",
        "text": "Chemotherapy can also affect healthy fast-growing cells, which causes side effects. Common ones are tiredness, "
                "nausea and vomiting, hair loss, mouth sores, loss of appetite, diarrhea or constipation, and a lower blood count "
                "that raises the risk of infection and bruising or bleeding. Which ones happen depends on the medicines used and "
                "differs from person to person. Many get better after treatment ends; hair usually starts to grow back a few "
                "months later. Medicines that prevent nausea exist, so tell your team if it is not controlled. A fever (about 38 C or 100.4 F "
                "or higher, or as your team advised), chills, unusual bleeding or bruising, or vomiting or diarrhea that does not stop "
                "need a call to the cancer team or a hospital visit right away. Do not take a fever-lowering medicine first "
                "unless your doctor says it is fine.",
        "source": "NCI 'Chemotherapy and You' (cancer.gov); American Cancer Society (cancer.org)",
    },
    {
        "title": "Radiation therapy for lung cancer: side effects",
        "keywords": "radiation radiotherapy side effects skin redness cough shortness of breath esophagitis swallowing tired "
                    "radiation ke side effects thakan nigalne mein dikkat "
                    "रेडिएशन विकिरण साइड इफेक्ट त्वचा लाल खांसी सांस निगलने में तकलीफ थकान",
        "text": "Radiation to the chest can affect healthy tissue near the tumor. The most common side effect is tiredness. "
                "The skin in the treated area may turn red, dry or sore, a bit like sunburn. The airway can get irritated, causing "
                "a cough or some shortness of breath. If the food pipe is in the treated area, swallowing can become painful, "
                "often from the second or third week. Most effects begin a few weeks into treatment and settle within weeks to "
                "months after it ends, but some, such as lung scarring with cough or breathlessness, can appear months or years "
                "later. Use only the skin products your radiation team suggests. Tell the team about new or worsening breathing "
                "trouble, painful swallowing, coughing up blood, or skin that blisters or breaks.",
        "source": "NCI radiation therapy side effects (cancer.gov); ASTRO RTAnswers; Cancer Research UK",
    },
    {
        "title": "Immunotherapy for lung cancer: side effects to report",
        "keywords": "immunotherapy checkpoint inhibitor immune side effects rash itching diarrhea colitis cough pneumonitis "
                    "immunotherapy ke side effects daane dast "
                    "इम्यूनोथेरेपी साइड इफेक्ट चकत्ते खुजली दस्त खांसी सांस",
        "text": "Immunotherapy medicines such as checkpoint inhibitors help the immune system find cancer cells. Sometimes the "
                "immune system also attacks healthy organs, which are called immune-related side effects. Common ones are "
                "tiredness, skin rash or itching, diarrhea, cough, nausea, poor appetite, constipation and muscle or joint pain. "
                "Less often there can be serious problems in the lungs, bowel, liver or hormone glands. Tell the cancer team "
                "straight away about any new symptom, such as a spreading or blistering rash, diarrhea or belly pain, a new "
                "cough or breathlessness, or a high fever, because early treatment keeps these problems milder. "
                "Do not treat diarrhea with shop-bought medicine alone before telling the team. Side effects can also start "
                "months after a dose, so it helps to carry a note saying you are on immunotherapy.",
        "source": "American Cancer Society (cancer.org, immune checkpoint inhibitors); NCI immunotherapy (cancer.gov); ASCO/NCCN guidance summarised by CURE",
    },
    {
        "title": "Targeted therapy for lung cancer: what it is and its side effects",
        "keywords": "targeted therapy EGFR ALK ROS1 BRAF KRAS mutation biomarker test tablets pills rash nail diarrhea pneumonitis "
                    "targeted therapy mutation test goli "
                    "टार्गेटेड थेरेपी म्यूटेशन जांच गोली दाने नाखून दस्त",
        "text": "Targeted therapy medicines act on a specific change (mutation) in the cancer cells. They are used only when "
                "a lab test on the tumor, called biomarker or mutation testing, finds a matching change such as EGFR, ALK, ROS1, BRAF "
                "or KRAS. Many are taken as tablets or capsules at home. Their side effects differ from chemotherapy. Common ones "
                "are skin rash or dry skin, nail changes, diarrhea, mouth sores, tiredness, and loss of appetite. Some "
                "(ALK/ROS1 type) can cause vision changes, swelling of hands or feet, or constipation. Rarely the lungs become "
                "inflamed (pneumonitis), so a new or worsening cough, fever or breathlessness must be reported to the "
                "doctor quickly. Over time the cancer may stop responding, which is why scans and check-ups continue. "
                "Never stop or change these tablets on your own.",
        "source": "American Cancer Society (targeted therapy for NSCLC, cancer.org); Canadian Cancer Society; Cleveland Clinic Journal of Medicine 2021",
    },
    {
        "title": "Eating well and loss of appetite during cancer treatment",
        "keywords": "nutrition diet food appetite weight loss eating cancer treatment protein calories small meals nausea "
                    "khana bhookh nahi lagti vajan kam protein "
                    "खाना भूख नहीं लगती वजन कम प्रोटीन पोषण कैंसर इलाज के दौरान क्या खाएँ",
        "text": "Treatment, pain, stress and tiredness can reduce appetite, and poor eating can lead to weakness and weight loss. "
                "Helpful ideas: eat small meals and snacks every 2 to 3 hours instead of 3 big meals, and eat by the clock if "
                "you do not feel hungry. Eat more at the time of day you feel best, often the morning. Choose foods "
                "rich in calories and protein, such as milk, curd, paneer, eggs, dal, nuts and soft cooked foods. "
                "Drink most fluids between meals so you do not fill up, and keep drinking enough through the day (about 2 litres "
                "is a common aim unless your doctor limits fluids). Bland foods may help with nausea. Make meals pleasant and "
                "eat with others when you can. Tell your team about eating problems, weight loss or "
                "vomiting, and ask about a dietitian. Ask your doctor before taking any vitamin or herbal supplement, because "
                "some can interact with cancer treatment. In very advanced illness, forcing food may not help, so follow your care team's advice.",
        "source": "NCI 'Eating Hints' and Nutrition in Cancer Care PDQ (cancer.gov); Mayo Clinic; Academy of Nutrition and Dietetics",
    },
    {
        "title": "Shortness of breath: easing it and when it is an emergency",
        "keywords": "shortness of breath breathlessness dyspnea saans phoolna saans lene mein takleef breathing exercise pursed lip fan "
                    "oxygen panic anxiety saans fulna "
                    "सांस फूलना सांस लेने में तकलीफ सांस की दिक्कत साँस की तकलीफ ऑक्सीजन पंखा",
        "text": "Breathlessness is common in lung cancer and can have many causes, such as the tumor, fluid around the lung, infection, "
                "a blood clot, treatment effects or anxiety. The team finds and treats the cause. Things that can help while you wait: "
                "sit upright or lean forward with your arms resting on a table, with your back and shoulders supported, "
                "and prop your head up with pillows at night. Breathe in through the nose and out slowly through pursed lips, as if "
                "blowing out a candle, taking longer to breathe out than in. Cool air from a fan or open window on the face "
                "helps many people. Rest between activities and plan tasks ahead. Doctors can also use oxygen and other treatments, "
                "so ask your team. Go to emergency care now (in India call 112) for sudden or severe breathlessness, blue or pale lips, "
                "chest pain, a fast or irregular heartbeat, swelling of one leg or arm, or coughing up blood. Call the cancer team "
                "the same day for any new or worsening breathlessness.",
        "source": "American Cancer Society tips for managing shortness of breath; Cancer Research UK; Canadian Cancer Society; NCI guidance as summarised by CURE",
    },
    {
        "title": "Palliative care: what it is (it is not only end-of-life care)",
        "keywords": "palliative care supportive care hospice comfort pain symptom control quality of life "
                    "palliative care kya hota hai hospice aaram dard "
                    "पैलिएटिव केयर उपशामक देखभाल हॉस्पिस आराम दर्द लक्षणों का इलाज",
        "text": "Palliative care is extra support that aims to improve quality of life for a person with a serious illness such as "
                "cancer. It deals with symptoms and side effects like pain, breathlessness, nausea and tiredness, and also with worry, "
                "low mood, family stress and practical concerns, and it helps with planning the care a person wants. "
                "It can start at any stage, even at diagnosis, and it is given together with cancer treatment, so having it does "
                "not mean stopping treatment or giving up. Hospice care is different: it is for the last phase of life, when treatment to "
                "control the cancer is no longer the goal, and it usually includes palliative care. Many hospitals and cancer centres "
                "have palliative care teams, and some teams visit the home. You or your family can ask the cancer team for a referral.",
        "source": "NCI palliative care fact sheet (cancer.gov); American Cancer Society (palliative vs hospice care)",
    },
    {
        "title": "Quitting smoking or tobacco: tips and free help in India",
        "keywords": "quit smoking stop tobacco cigarette bidi gutka quitline helpline nicotine craving withdrawal "
                    "smoking chhodna tambaku chhodna quitline helpline number "
                    "धूम्रपान छोड़ना तंबाकू छोड़ना सिगरेट बीड़ी गुटखा क्विटलाइन हेल्पलाइन नंबर",
        "text": "Quitting is the best step for lung health, and it is worth doing even after a lung cancer diagnosis. "
                "In India you can call the free National Tobacco Quitline on 1800-11-2356 (toll-free) for counselling in many "
                "languages, and the government's mCessation service offers support by phone messages (011-22901701). "
                "General tips: set a quit date, tell family and friends, remove cigarettes, bidis and tobacco from home and work, "
                "avoid or plan for your usual triggers (tea breaks, alcohol, stress), keep your hands and mouth busy, and move "
                "around when a craving comes, because cravings pass in minutes. Many people need more than one attempt, "
                "so a slip is not a failure. Ask a doctor about quit-smoking medicines and nicotine replacement, since the right "
                "choice and dose depend on the person.",
        "source": "MoHFW National Tobacco Control Programme (ntcp.mohfw.gov.in) for the quitline numbers; quitting tips are standard public-health guidance (verify before citing)",
    },
    {
        "title": "Follow-up visits and scans after lung cancer treatment",
        "keywords": "follow up check up scan CT scan PET surveillance recurrence come back after treatment survivorship "
                    "follow up scan kab karwana hai dobara cancer wapas "
                    "फॉलो-अप जांच सीटी स्कैन इलाज के बाद दोबारा कैंसर लौटना निगरानी",
        "text": "After treatment, regular check-ups look for side effects and for any sign that the cancer has come back or a "
                "new one has started. The plan depends on the type and stage of cancer and on the treatment you had, so follow "
                "your own team's schedule. As a rough example, visits are often every few months in the first two to three years, "
                "then every 6 months, then once a year. A chest CT scan is the usual test. For people treated with curative "
                "intent, one expert guideline suggests a chest CT every 6 months for 2 years and then yearly, and it does not advise "
                "routine PET-CT. Do not wait for the next appointment if you notice new symptoms, such as a new cough, breathlessness, "
                "pain, weight loss or a lump. Feeling anxious before scans is very common, and talking to your team "
                "or a counsellor can help. Keep copies of your reports and ask for a written survivorship care plan.",
        "source": "ASCO surveillance guideline (J Clin Oncol 2020); Canadian Cancer Society; American Cancer Society; Cancer Research UK",
    },
    {
        "title": "Questions to ask your cancer doctor",
        "keywords": "questions to ask doctor appointment diagnosis treatment second opinion clinical trial side effects "
                    "doctor se kya poochhe appointment sawal second opinion "
                    "डॉक्टर से क्या पूछें सवाल अपॉइंटमेंट दूसरी राय इलाज के विकल्प",
        "text": "It helps to write questions down, take a family member or friend, and note the answers or ask if you may record "
                "the visit. Ideas to choose from: What type and stage is my cancer, and what tests were done? What are my "
                "treatment choices, and what is the goal of each (cure, control or comfort)? What are the benefits, risks and likely "
                "side effects, and which ones mean I should call you? How long will treatment last, and how will we know it is working? "
                "Is there a test for gene changes (biomarker test) that could open up other options? Should I get a "
                "second opinion, and is a clinical trial suitable? What will it cost, and who can help with practical or financial "
                "worries? What can I do for my diet, activity and sleep? Whom do I call, and when, between appointments? "
                "You can use the questions that fit you, add your own, and skip the rest.",
        "source": "NCI 'Questions to Ask Your Doctor about Cancer' (cancer.gov); American Cancer Society; Canadian Cancer Society",
    },
    {
        "title": "Dizziness",
        "keywords": "dizziness dizzy giddy lightheaded vertigo spinning chakkar aana sir ghoomna balance faint "
                    "chakkar chakkar aana "
                    "चक्कर आना सिर घूमना सिर चकराना कमज़ोरी बेहोशी जैसा लगना",
        "text": "Dizziness is common and usually passes by itself. Common causes include standing up too fast, not drinking "
                "enough fluids, low blood sugar from skipping meals, an ear problem, a cold or flu, anxiety, and side effects of "
                "some medicines. What helps: sit or lie down until it passes, then get up slowly; drink water; eat regularly; "
                "avoid alcohol, tobacco and too much caffeine; and do not drive, climb or use machinery while dizzy. See a doctor if it keeps "
                "coming back, starts suddenly, or began after a new medicine. Go to emergency care now (in India call 112) if dizziness comes with "
                "a severe sudden headache, chest pain, fainting, a fast or irregular heartbeat, weakness or numbness of the face, arm or "
                "leg, slurred speech, double or lost vision, hearing loss or confusion, which can be signs of a stroke or heart problem. "
                "During cancer treatment, tell the care team about new dizziness.",
        "source": "NHS (nhs.uk dizziness and vertigo); Mayo Clinic; MedlinePlus",
    },
    {
        "title": "Stomach pain (abdominal pain)",
        "keywords": "stomach ache stomach pain abdominal pain tummy ache cramps belly pain bloating gas indigestion vomiting "
                    "pet dard pet mein dard pet mein maroda gas ulti "
                    "पेट दर्द पेट में दर्द मरोड़ गैस पेट फूलना अपच उल्टी",
        "text": "Most stomach aches are not serious and settle in a few days. Common causes are gas, indigestion, constipation "
                "and a stomach bug or food poisoning. Mild pain can be eased with rest, plenty of water, a warm (not hot) pack on the "
                "tummy, small bland meals, and less tea, coffee and alcohol. A pharmacist can advise on gas or indigestion remedies. "
                "See a doctor if the pain keeps coming back or does not go away, if you lose weight without trying, have trouble "
                "swallowing, a lump in the tummy, or diarrhea or vomiting that lasts more than a few days. Go to emergency care now (in "
                "India call 112) for sudden or severe pain, a tummy that is painful to touch, vomiting blood or vomit that looks "
                "like coffee grounds, black sticky or bloody stools, being unable to pass urine, stool or gas, chest pain, "
                "trouble breathing, or fainting. Cancer treatment can also cause stomach problems, so tell the care team.",
        "source": "NHS (nhs.uk stomach ache); HSE Ireland; Healthdirect Australia",
    },
    {
        "title": "Constipation",
        "keywords": "constipation kabz hard stool not passing motion bowel fibre laxative "
                    "kabz motion saaf nahi hota pet saaf nahi "
                    "कब्ज पेट साफ नहीं होना कड़ा मल फाइबर रेचक",
        "text": "Constipation means passing stool less often than usual or with difficulty, often with hard stools, bloating or "
                "cramps. Common causes are too little fibre, too little fluid, being less active, ignoring the urge to go, stress, "
                "and some medicines, including strong painkillers and some cancer treatments. What helps: eat more fibre (fruit, "
                "vegetables, whole grains, dal, oats), drink plenty of water and avoid alcohol, take a daily walk or other exercise, "
                "go when you feel the urge, and try a regular morning routine. If this is not enough, a pharmacist can suggest "
                "a laxative for short-term use. See a doctor if constipation does not improve, keeps coming back, or you "
                "notice blood in the stool, weight loss you cannot explain, constant tiredness, tummy pain or a sudden change in bowel "
                "habit. If you are on cancer treatment or painkillers, tell the care team before starting any laxative.",
        "source": "NHS (nhs.uk constipation and laxatives); HSE Ireland; Self-Care Forum fact sheet",
    },
    {
        "title": "Trouble sleeping (insomnia)",
        "keywords": "insomnia sleep trouble sleeping cannot sleep sleepless neend nahi aati neend na aana restless night "
                    "neend ki dikkat neend nahi aati "
                    "नींद न आना अनिद्रा नींद की दिक्कत रात को नींद नहीं आती बेचैनी",
        "text": "Many people sleep badly at times, and worry, pain, a noisy or hot room, caffeine, alcohol, nicotine, an "
                "irregular routine and some medicines (steroids, for example) can all play a part. Habits that help: go to bed "
                "and get up at about the same time every day, even on days off; get daylight and some activity during the day; avoid naps; "
                "keep tea, coffee and cola for the morning; avoid heavy meals, alcohol and smoking near bedtime; keep the bedroom dark, "
                "quiet and comfortable; and stop phone and TV screens about an hour before bed. A calm routine such as reading, "
                "slow breathing or a warm drink can help. If you cannot sleep, get up and do something quiet until you feel sleepy "
                "instead of lying awake. See a doctor if poor sleep lasts for weeks or affects your daily life. "
                "Do not take sleeping tablets unless a doctor prescribes them, as they can have side effects and cause dependence. "
                "During cancer treatment, tell the care team about sleep problems, pain or low mood.",
        "source": "NHS (nhs.uk insomnia and Every Mind Matters sleep tips); NI Direct",
    },
    {
        "title": "Dehydration: signs and what to do",
        "keywords": "dehydration dry mouth thirst dark urine less urine tired water loss paani ki kami pyaas peshab "
                    "body mein paani kam ORS "
                    "पानी की कमी निर्जलीकरण डिहाइड्रेशन प्यास गहरा पीला पेशाब मुंह सूखना ओआरएस",
        "text": "Dehydration means the body has lost more fluid than it has taken in, for example from vomiting, diarrhea, "
                "fever, heat, sweating or not drinking enough. Early signs: thirst, dry mouth and lips, dark yellow and "
                "strong-smelling urine (healthy urine is pale yellow), passing urine less often, tiredness, headache and feeling dizzy or "
                "light-headed. Older people and young children are at higher risk. What helps: drink water or oral rehydration "
                "solution (ORS) regularly; if you feel sick, take small sips and slowly drink more; "
                "rest in a cool place. Ask a pharmacist which ORS suits you or your child, and babies and children "
                "should not be given plain water alone when badly dehydrated. See a doctor if you do not improve, or "
                "if vomiting or diarrhea lasts more than a day. Get emergency help now (in India call 112) for confusion, "
                "fainting or severe dizziness, a fast pulse, very little or no urine all day, or if someone is "
                "very drowsy. People on cancer treatment can dehydrate quickly, so call the care team early.",
        "source": "NHS (nhs.uk dehydration); HSE Ireland; NI Direct; UW Medicine oral rehydration handout",
    },
    {
        "title": "Minor cuts and wounds: first aid",
        "keywords": "cut wound graze scrape bleeding injury first aid dressing infection tetanus dog bite animal bite "
                    "chot ghav kat gaya khoon beh raha kutte ka katna "
                    "चोट घाव कट जाना खून बहना पट्टी संक्रमण टिटनेस कुत्ते का काटना",
        "text": "For a minor cut or scrape: wash your hands, then press firmly on the wound with a clean cloth until the bleeding "
                "stops, which can take 20 to 30 minutes, and keep pressing without lifting to check. Rinse the wound well with clean "
                "running water, wash the skin around it with soap, and do not use hydrogen peroxide or iodine in the wound. Cover it with "
                "a clean, non-stick dressing and keep it clean. Get medical help the same day if the wound is deep, "
                "gaping, dirty, or on the face, near the eye, or on the palm, if it was caused by a bite or a rusty or dirty object, "
                "or if you are unsure about your tetanus shots. Any animal bite (dog, cat, monkey) needs a doctor the same "
                "day: wash it well with soap and running water first, because rabies treatment may be needed. Signs of infection are spreading redness, "
                "swelling, warmth, increasing pain, pus, a bad smell, red streaks or fever. Go to emergency care now (in India call "
                "112) if bleeding will not stop, blood spurts out, or something is stuck in the wound. During chemotherapy, even "
                "a small wound or a fever needs a call to the cancer team, because the body fights infection less well.",
        "source": "NHS (nhs.uk cuts and grazes); Mayo Clinic first aid; Healthdirect Australia; Ministry of Health Singapore",
    },
]
