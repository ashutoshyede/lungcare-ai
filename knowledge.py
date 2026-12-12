"""Medical knowledge base and the search over it."""
import numpy as np
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# =====================================================================
# MEDICAL KNOWLEDGE BASE
# Source labels:
#   "NCI PDQ"  = core facts checked against NCI (cancer.gov) patient information
#   "General medical knowledge" = written in simple words from standard references,
#                                  NOT individually verified. Verify before citing in a paper.
# To add more knowledge later: add a new dict to this list.
# =====================================================================
NCI = "NCI PDQ patient information (cancer.gov)"
GEN = "General medical knowledge (verify before citing)"

KB = [
    {
        "title": "Lung cancer: the two main types",
        "keywords": "lung cancer types kitne prakar fefde ka cancer kainsar NSCLC SCLC",
        "text": "There are two main types of lung cancer: non-small cell lung cancer (NSCLC) and small cell lung cancer (SCLC). NSCLC is more common. Small cell lung cancer is less common and grows and spreads fast. The names come from how the cancer cells look under a microscope. The type matters because treatment plans are different.",
        "source": NCI,
    },
    {
        "title": "Non-small cell lung cancer (NSCLC) subtypes",
        "keywords": "adenocarcinoma squamous cell large cell carcinoma LUAD LUSC subtype",
        "text": "NSCLC has several subtypes named after the cells involved. The three main ones are adenocarcinoma (the most common, often starts in the outer parts of the lung, and is the most common type in people who never smoked), squamous cell carcinoma (usually starts in the larger airways in the middle of the lung and is strongly linked to smoking) and large cell carcinoma (less common). Less common ones include adenosquamous carcinoma, sarcomatoid carcinoma and carcinoid tumor. In this project, LUAD means adenocarcinoma and LUSC means squamous cell carcinoma.",
        "source": NCI,
    },
    {
        "title": "Small cell lung cancer (SCLC)",
        "keywords": "small cell lung cancer limited extensive stage fast growing",
        "text": "Small cell lung cancer is fast-growing and mostly linked to smoking. Its main types are small cell carcinoma and combined small cell carcinoma. It is often described as limited stage (cancer in one side of the chest, within an area that can be treated with radiation) or extensive stage (spread widely in the lung or to other parts of the body). Treatment usually relies on chemotherapy, radiation and sometimes immunotherapy. Surgery is used in only a small number of patients.",
        "source": NCI,
    },
    {
        "title": "Risk factors for lung cancer",
        "keywords": "risk factors causes kaaran smoking cigarette bidi tambaku radon asbestos pollution pradushan chulha",
        "text": "Smoking is the most important risk factor for lung cancer, and risk goes up further when smoking is combined with other risk factors. Other risk factors include secondhand smoke, radon gas in homes, asbestos and other workplace exposures (arsenic, chromium, nickel, diesel exhaust), air pollution, earlier radiation to the chest, and a family history of lung cancer. In India, smoke from cooking with wood or biomass and heavy air pollution are also discussed as risks. Having a risk factor does not mean a person will definitely get cancer, and people with no risk factors can also get it. Some risk factors, like smoking, can be changed.",
        "source": NCI,
    },
    {
        "title": "Symptoms of lung cancer",
        "keywords": "symptoms lakshan signs khansi cough saans phoolna chest pain seene mein dard khoon weight loss",
        "text": "Lung cancer may cause no symptoms at all in early stages. Signs can include a cough that does not go away, shortness of breath, chest pain, wheezing, coughing up blood, hoarse voice, feeling very tired, loss of appetite and unexplained weight loss. These symptoms can also be caused by other conditions such as infections or TB, so symptoms alone do not mean cancer. A cough lasting more than 3 weeks should be checked by a doctor.",
        "source": NCI,
    },
    {
        "title": "Danger signs: when to see a doctor urgently",
        "keywords": "emergency red flag danger khatra turant doctor coughing blood trouble breathing saans lene mein dikkat",
        "text": "Go to a doctor or emergency service immediately for: trouble breathing, coughing up a lot of blood, severe chest pain, fainting, confusion, blue lips, very high fever that does not come down, or sudden weakness of the face, arm or leg. In India the emergency number is 112.",
        "source": GEN,
    },
    {
        "title": "How lung cancer is diagnosed",
        "keywords": "diagnosis test jaanch CT scan biopsy X-ray PET bronchoscopy kaise pata chalta hai",
        "text": "Tests that look at the lungs are used to diagnose and stage lung cancer. Common ones are chest X-ray, CT scan, PET-CT scan, and a biopsy (taking a small piece of tissue to check under a microscope). Biopsy can be done with a needle, with a camera through the airways (bronchoscopy) or by surgery. Blood tests alone are not used to diagnose lung cancer. Tests on the tumor tissue (for example EGFR, ALK, PD-L1) are done to choose the best treatment. Diagnosis and staging tests are often done at the same time.",
        "source": NCI,
    },
    {
        "title": "Stages of lung cancer (NSCLC)",
        "keywords": "stage stages I II III IV staging TNM charan matlab stage 3 stage 4",
        "text": "NSCLC stages run from 0 to IV. Stage I is divided into IA and IB, stage II into IIA and IIB, and stage IV into IVA and IVB. In simple words: Stage I means a small cancer only in the lung. Stage II means a larger cancer or spread to nearby lymph nodes. Stage III means more spread to lymph nodes in the middle of the chest or nearby structures. Stage IV means the cancer has spread to other parts of the body, such as the other lung, fluid around the lung, brain, bones or liver. Doctors decide stage using the TNM system (tumor size, lymph nodes, metastasis). If lung cancer spreads, for example to the brain, the cells there are still lung cancer cells.",
        "source": NCI,
    },
    {
        "title": "Treatment options for lung cancer (overview)",
        "keywords": "treatment ilaj surgery radiation chemotherapy immunotherapy targeted therapy operation",
        "text": "Treatment depends on the type (NSCLC or SCLC), stage, tumor test results and the person's general health. Main options are surgery (best chance of cure in early stages), radiation therapy, chemotherapy, targeted therapy (drugs aimed at specific changes in the cancer cell) and immunotherapy (helps the immune system fight cancer). Often these are combined. Palliative care helps with symptoms and quality of life at any stage. The treatment plan must always be made by the patient's cancer team (oncologist).",
        "source": NCI,
    },
    {
        "title": "Names of lung cancer medicines (information only, doctor must prescribe)",
        "keywords": "cancer medicine dawai drug names osimertinib erlotinib gefitinib afatinib alectinib crizotinib pembrolizumab nivolumab atezolizumab durvalumab cisplatin carboplatin pemetrexed paclitaxel etoposide",
        "text": "Examples of medicine groups used in lung cancer (names for information only): Targeted drugs for EGFR changes: osimertinib, erlotinib, gefitinib, afatinib. Targeted drugs for ALK changes: alectinib, crizotinib, brigatinib, lorlatinib. Immunotherapy: pembrolizumab, nivolumab, atezolizumab, durvalumab. Chemotherapy: cisplatin, carboplatin, pemetrexed, paclitaxel, gemcitabine, and etoposide (often used in small cell lung cancer). Which drug is right depends on tumor test results, stage and health. These are strong medicines with serious side effects. They must NEVER be taken on one's own: only if the patient's own oncologist prescribes them, and the plan should be verified with the doctor.",
        "source": GEN,
    },
    {
        "title": "Lung cancer screening",
        "keywords": "screening low dose CT LDCT jaanch kaun karwaye high risk smoker",
        "text": "Screening means testing people with no symptoms. For people at high risk, a yearly low-dose CT scan (LDCT) can find lung cancer early. In the US, guidelines suggest it for adults roughly 50 to 80 years old with a heavy smoking history (about 20 pack-years) who still smoke or quit within the past 15 years. Guidelines differ between countries, and chest X-ray is not recommended for routine screening. A doctor can say whether screening is right for a particular person.",
        "source": GEN,
    },
    {
        "title": "Prevention: lowering lung cancer risk",
        "keywords": "prevention bachav kaise bachen quit smoking chhodna tambaku secondhand radon pollution",
        "text": "The most effective step is to not smoke, or to quit. Quitting helps at any age, and doctors can help with counseling and quit-smoking medicines. Also avoid secondhand smoke, test homes for radon where it is a known problem, use protective equipment at jobs with dust or chemicals, use cleaner cooking fuel and good ventilation, and reduce exposure to heavy air pollution (for example masks on very polluted days). Healthy food and regular exercise support overall health.",
        "source": GEN,
    },
    {
        "title": "Survival, prognosis and what the numbers mean",
        "keywords": "survival prognosis life expectancy kitna jeeyega chances survival rate umeed",
        "text": "Survival numbers are statistics from groups of patients, not predictions for one person. In general, the earlier the stage at diagnosis, the better the outlook, and stage IV has the lowest survival. Age, general health, tumor type, tumor test results and response to treatment also matter. Newer treatments (targeted therapy, immunotherapy) have improved outcomes for many people, so old numbers can be pessimistic. Only the treating doctor can discuss an individual's outlook.",
        "source": GEN,
    },
    {
        "title": "About the LungCare AI survival model (this project)",
        "keywords": "survival model project LungCare AI Cox TCGA accuracy C-index kaise kaam karta hai",
        "text": "The Survival Estimate page uses a penalized Cox proportional hazards model trained on about 1,000 patients from TCGA-LUAD and TCGA-LUSC. It uses only four inputs: age, stage, sex and cancer type. On a locked test set its C-index was about 0.68, and on an outside LUAD cohort (GSE72094) about 0.64, which is moderate. A C-index of 0.5 is random guessing and 1.0 is perfect. The model is weaker for stage III-IV patients, and in the outside cohort it was over-optimistic for the highest-risk patients. It is a research prototype and not for medical decisions.",
        "source": "LungCare AI project results",
    },
    {
        "title": "Fever: what to do",
        "keywords": "fever bukhaar temperature tez bukhar paracetamol viral dengue malaria typhoid",
        "text": "Fever means body temperature of about 38 C (100.4 F) or higher. Most fevers come from viral infections and settle in a few days. Home care: rest, plenty of fluids (water, ORS, soups), light food, light clothing and a lukewarm sponge. Paracetamol is the usual first medicine for fever and pain in adults. The dose depends on age and weight, so follow the packet or ask a doctor or pharmacist, and do not give aspirin to children or teenagers. See a doctor if fever lasts more than 3 days, is very high, or comes with severe headache, rash, bleeding, stiff neck, trouble breathing, repeated vomiting, severe weakness or confusion. In India, high fever with body ache needs a doctor's check for dengue, malaria or typhoid. Avoid taking antibiotics on your own.",
        "source": GEN,
    },
    {
        "title": "Common cold and flu",
        "keywords": "cold flu sardi zukaam nazla runny nose chheenk sneezing",
        "text": "Colds and flu are usually caused by viruses and get better by themselves in about a week. Antibiotics do not work on viruses. Care: rest, warm fluids, steam inhalation, warm salt-water gargle for sore throat, saline nose drops and enough sleep. Paracetamol can ease fever and body pain, and an antihistamine like cetirizine is commonly used for a runny nose or sneezing, though it can cause sleepiness. Check with a pharmacist or doctor first if you have other illnesses, are pregnant, or are giving medicine to a child. See a doctor if symptoms last more than 10 days, get worse, or you have trouble breathing or chest pain.",
        "source": GEN,
    },
    {
        "title": "Cough",
        "keywords": "cough khansi dry cough balgam phlegm TB tuberculosis lasting cough",
        "text": "Most coughs after a cold settle in 1 to 3 weeks. Warm fluids, honey with warm water (not for babies under 1 year), steam and avoiding smoke and dust can help. A cough that lasts more than 3 weeks, or comes with blood, weight loss, night sweats, fever or breathlessness needs a doctor's check, because TB, asthma and lung cancer can also cause long cough. Cough syrups should be chosen with a pharmacist or doctor, especially for children.",
        "source": GEN,
    },
    {
        "title": "Headache",
        "keywords": "headache sar dard migraine tension head pain",
        "text": "Most headaches are tension-type or related to tiredness, dehydration, hunger, eye strain or poor sleep. Rest, water, a light meal and a break from screens can help. Paracetamol is a common first choice for mild headache in adults. Get urgent medical help for a sudden, very severe headache, headache after a head injury, or headache with fever and stiff neck, weakness, confusion, vision changes or fainting. See a doctor if headaches are frequent or getting worse.",
        "source": GEN,
    },
    {
        "title": "Sore throat",
        "keywords": "sore throat gala kharash gale mein dard tonsils",
        "text": "Sore throat is usually viral. Warm salt-water gargles, warm fluids, honey with warm water and rest help. Paracetamol can ease pain. See a doctor if it lasts more than a week, if swallowing or breathing is hard, or if there is high fever or white patches in the throat, because a bacterial infection might need a doctor-prescribed antibiotic.",
        "source": GEN,
    },
    {
        "title": "Acidity and heartburn",
        "keywords": "acidity heartburn gas jalan pet dard antacid indigestion",
        "text": "Acidity often improves by eating smaller meals, avoiding very spicy or oily food, not lying down right after eating, limiting tea, coffee, alcohol and smoking. Antacids from a pharmacy can give short relief. See a doctor if it happens often, or comes with trouble swallowing, black stools, vomiting blood, weight loss or chest pain, because chest pain can also be a heart problem.",
        "source": GEN,
    },
    {
        "title": "Diarrhea and dehydration",
        "keywords": "diarrhea loose motion dast ORS dehydration pet kharab vomiting ulti",
        "text": "The main danger of diarrhea and vomiting is losing too much water. Drink ORS (oral rehydration solution), water, coconut water and light foods like rice, banana and curd. See a doctor quickly if there is blood in stool, high fever, diarrhea for more than 2 days, signs of dehydration (very dry mouth, little urine, dizziness), or if a child, an elderly person or a pregnant woman is affected.",
        "source": GEN,
    },
    {
        "title": "Body pain and muscle ache",
        "keywords": "body pain muscle ache badan dard joint pain kamar dard weakness",
        "text": "Body aches after exertion or with a viral illness usually improve with rest, fluids and warm compresses. Paracetamol is a common first medicine for mild pain. Pain relievers like ibuprofen can upset the stomach and affect kidneys and are not suitable for everyone, so check with a doctor or pharmacist first. See a doctor if pain is severe, lasts more than a week, follows an injury, or comes with fever and rash.",
        "source": GEN,
    },
]


# ---------------------------------------------------------------- retrieval
@st.cache_resource
def build_index():
    docs = [f'{e["title"]} {e["keywords"]} {e["title"]} {e["keywords"]} {e["text"]}' for e in KB]
    vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), lowercase=True, sublinear_tf=True)
    mat = vec.fit_transform(docs)
    return vec, mat


def retrieve(history, k=3, min_score=0.10):
    """Find the knowledge entries closest to the last two user messages."""
    user_msgs = [m["content"] for m in history if m["role"] == "user"][-2:]
    query = " ".join(user_msgs)
    if not query.strip():
        return []
    vec, mat = build_index()
    scores = cosine_similarity(vec.transform([query]), mat)[0]
    order = np.argsort(scores)[::-1][:k]
    return [KB[i] for i in order if scores[i] >= min_score]


def make_context(entries):
    if not entries:
        return "\n\nKNOWLEDGE BASE EXCERPTS: (none matched this question)"
    blocks = []
    for e in entries:
        blocks.append(f'- {e["title"]} [source: {e["source"]}]\n  {e["text"]}')
    return "\n\nKNOWLEDGE BASE EXCERPTS:\n" + "\n".join(blocks)
