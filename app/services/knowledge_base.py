"""Extensible field-pack knowledge base for the Master CreoX API.

Design: knowledge is organised as *field packs* (cyber-security,
indian-laws, programming, ai-ml, study, video-creation, motivation,
science, history, festival-culture, project-registry). Each pack is a
list of structured entries with keywords; retrieval scores entries
across all fields (or one field) and returns the best matches with
their source, so answers stay checkable instead of invented.

This is a *growing* knowledge base seeded with solid starter entries
per field — it is not literally all world knowledge, and the engine
keeps its honest fallback outside the packs. To add a field, see
docs/knowledge-packs.md: add a pack description + entries here, add a
test query, done. No endpoint or engine change is needed.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from app.services.knowledge_ccpp import _CCPP_TOPICS


@dataclass(frozen=True)
class KnowledgeEntry:
    id: str
    field: str
    title: str
    keywords: tuple[str, ...]
    content: str
    source: str


PACKS: dict[str, str] = {
    "cyber-security": "Scam awareness, safe habits and the 3-niyam rule for common frauds.",
    "indian-laws": "Indian cyber-law sections with penalties (IT Act, BNS, DPDP, POCSO, Copyright).",
    "programming": "Python, Java, JavaScript basics plus the existing C/C++ cheat-sheet slice.",
    "ai-ml": "AI/ML concepts in plain words: models, training, prompts, agents, safety.",
    "study": "Study methods, exam habits and core school/college concepts.",
    "video-creation": "Animated video workflow: script, scenes, voice, caption, pin, per topic type.",
    "motivation": "Habits and mindset: early rising, consistency, discipline, failure.",
    "science": "Everyday science explained simply, without falsifying.",
    "history": "Key dates and events, verified figures, honest rounding.",
    "festival-culture": "Festivals: what we do, origin, meaning, celebrate well and safely.",
    "project-registry": "Akash's own projects, so the API can act as their shared brain. Private projects are name-only.",
}

_ENTRIES: list[KnowledgeEntry] = []


def _e(field: str, slug: str, title: str, keywords: list[str],
       content: str, source: str) -> None:
    _ENTRIES.append(KnowledgeEntry(
        id=f"{field}:{slug}", field=field, title=title,
        keywords=tuple(keywords), content=content, source=source))


# ---------------------------------------------------------------- cyber
_SAFETY = "Hindi cyber-safety series (160+ videos); report fraud on 1930 / cybercrime.gov.in"
_e("cyber-security", "3-niyam", "3 niyam rule for any scam",
   ["3 niyam", "teen niyam", "scam se bachna", "fraud se kaise bache", "safety rules"],
   "3 niyam for almost every scam: 1) Official app/website/number se hi kaam karo, "
   "ad ya message wale link se nahi. 2) Advance paisa, OTP ya PIN kabhi mat do — "
   "bank/company kabhi nahi maangti. 3) Hadd se sasta daam, bada inaam ya jaldi ka "
   "pressure dikhe to ruk jao, wahi khatra hai. Paisa gaya ho to turant 1930 par "
   "call karo aur cybercrime.gov.in par report karo — jaldi report se paisa freeze "
   "hone ka chance badhta hai.", _SAFETY)
_e("cyber-security", "fake-hotel-booking", "Fake hotel booking scam",
   ["fake hotel", "hotel booking scam", "new year hotel", "advance gaya hotel"],
   "Fake hotel booking: thag asli hotel ki nakli website par search ad chalata hai, "
   "aadha daam dikhakar personal UPI par advance leta hai, phir number band. "
   "3 niyam: official app/website se book karo; advance personal UPI par kabhi mat "
   "bhejo; hadd se sasta daam + jaldi ka pressure = khatra. Law: BNS 318(4) "
   "dhokhadhadi, 7 saal tak jail + fine; IT Act 66D, 3 saal + Rs. 1 lakh tak fine. "
   "Report: 1930 / cybercrime.gov.in.", _SAFETY)
_e("cyber-security", "bank-sms", "Fake bank SMS / sender ID",
   ["bank sms", "fake sms", "sender id", "vm hdfcbk", "sms alert"],
   "Bank SMS pehchan: asli bank SMS 10-digit mobile number se nahi aata, header "
   "se aata hai jaise VM-HDFCBK ya AD-SBIINB. Phir bhi sender ID spoof ho sakta "
   "hai, isliye link par click mat karo — official app kholo ya card ke peeche "
   "wale number par call karke verify karo. Note: 1 Jan 2027 se Rs. 500 ya usse "
   "kam ke electronic transaction par SMS bank ki policy par hoga, email alert "
   "har amount par chalega. Report: 1930 / cybercrime.gov.in.", _SAFETY)
_e("cyber-security", "digital-arrest", "Digital arrest scam",
   ["digital arrest", "fake police call", "cbi call", "video call arrest"],
   "Digital arrest scam: fake police/CBI officer video call par darata hai ki "
   "tumhara naam kisi case me hai, aur 'digital arrest' bolkar paisa maangta hai. "
   "Sach: police kabhi video call par arrest nahi karti aur na paisa maangti hai. "
   "Call kaato, ghar walo ko batao, 1930 / cybercrime.gov.in par report karo.", _SAFETY)
_e("cyber-security", "fake-job", "Fake job / work-from-home scam",
   ["fake job", "job scam", "work from home scam", "task scam", "registration fee job"],
   "Fake job scam: pehle chhota task, chhota paisa, phir 'registration fee' ya "
   "bada deposit. Sach: asli company naukri ke liye paisa nahi maangti — fee "
   "maange to wahi scam hai. Company ki official website par opening verify karo, "
   "personal UPI par kabhi mat bhejo. Report: 1930 / cybercrime.gov.in.", _SAFETY)
_e("cyber-security", "loan-app", "Fake loan app scam",
   ["loan app", "fake loan", "instant loan scam", "loan app harassment"],
   "Fake loan apps: bina check ke loan ka lalach, phir contacts/photos access "
   "karke blackmail aur zyada vasuli. Sirf RBI-registered NBFC/bank ke official "
   "app se loan lo, app permissions check karo, gallery/contacts access kabhi mat "
   "do. Blackmail ho to paisa mat do, 1930 / cybercrime.gov.in par report karo.", _SAFETY)
_e("cyber-security", "deepfake-blackmail", "Deepfake photo blackmail",
   ["deepfake", "photo blackmail", "sextortion", "morphed photo", "fake photo blackmail"],
   "Deepfake/morphed photo blackmail: ghabrao mat, paisa bilkul mat do — paisa "
   "dene se maang badhti hai. Screenshot/evidence rakho, account block + report "
   "karo, 1930 / cybercrime.gov.in par shikayat karo. Law: BNS 308 extortion, "
   "IT Act 66E privacy violation aur 67 obscene material. Ye sharm ki baat nahi, "
   "thag ka jurm hai.", _SAFETY)
_e("cyber-security", "govt-scheme", "Fake government scheme / yojana agent",
   ["fake yojana", "sarkari yojana scam", "pm kisan scam", "subsidy scam", "fake agent"],
   "Fake sarkari yojana agent: PM-Kisan, subsidy, ration, Ayushman jaise naam par "
   "fake link aur fee. Sach: sarkari yojana ka paisa seedha bank account (DBT) me "
   "aata hai, agent ko fee kabhi nahi lagti. Sirf official .gov.in website ya CSC "
   "centre se kaam karo. Report: 1930 / cybercrime.gov.in.", _SAFETY)

# ----------------------------------------------------------------- laws
_LAW = "laws-india.md (hindi-cyber-safety-video-skill); re-verify against India Code"
_LAWS = [
    ("it-43", "IT Act 43", ["it act 43", "section 43", "unauthorised access"],
     "IT Act s.43: unauthorised access/damage to a computer system. Civil "
     "liability — compensation to the affected person; no jail under s.43 itself."),
    ("it-66", "IT Act 66", ["it act 66", "section 66", "computer related offences"],
     "IT Act s.66: computer-related offences (dishonest/fraudulent acts under "
     "s.43). Up to 3 years, or fine up to Rs. 5 lakh, or both."),
    ("it-66c", "IT Act 66C identity theft", ["66c", "identity theft", "password chori law"],
     "IT Act s.66C: identity theft (password, signature, unique ID misuse). "
     "Up to 3 years + fine up to Rs. 1 lakh."),
    ("it-66d", "IT Act 66D cheating by personation", ["66d", "cheating by personation", "online dhokhadhadi law"],
     "IT Act s.66D: cheating by personation using a computer resource. Up to "
     "3 years + fine up to Rs. 1 lakh. Scam videos me BNS 318(4) ke saath jodte hain."),
    ("it-66e", "IT Act 66E privacy violation", ["66e", "privacy violation law", "private photo law"],
     "IT Act s.66E: violation of privacy (capturing/publishing private images). "
     "Up to 3 years, or fine up to Rs. 2 lakh, or both."),
    ("it-67", "IT Act 67 obscene material", ["it act 67", "obscene material law"],
     "IT Act s.67: publishing/transmitting obscene material electronically. "
     "First: up to 3 years + fine up to Rs. 5 lakh. Repeat: up to 5 years + "
     "fine up to Rs. 10 lakh."),
    ("it-67a", "IT Act 67A sexually explicit", ["67a", "sexually explicit law"],
     "IT Act s.67A: publishing/transmitting sexually explicit material. First: "
     "up to 5 years + fine up to Rs. 10 lakh. Repeat: up to 7 years + fine up "
     "to Rs. 10 lakh."),
    ("it-67b", "IT Act 67B child material", ["67b", "csam law", "child material law"],
     "IT Act s.67B: child sexual abuse material — creating, keeping, viewing, "
     "forwarding. First: up to 5 years + fine up to Rs. 10 lakh. Explainer only."),
    ("it-69", "IT Act 69 interception", ["it act 69", "interception law"],
     "IT Act s.69: government power of interception/decryption directions. "
     "Non-compliance 69(4): up to 7 years + fine."),
    ("it-69a", "IT Act 69A blocking", ["69a", "website block law", "blocking power"],
     "IT Act s.69A: government power to block public access to information. "
     "Non-compliance 69A(3): up to 7 years + fine."),
    ("it-69b", "IT Act 69B traffic data", ["69b", "traffic data law"],
     "IT Act s.69B: monitoring/collecting traffic data. Non-compliance 69B(4): "
     "up to 1 year OR fine up to Rs. 1 crore (Jan Vishwas 2023 — purana 3-year "
     "figure kabhi mat bolo)."),
    ("it-70", "IT Act 70 protected systems", ["it act 70", "protected system", "critical infrastructure law"],
     "IT Act s.70: protected systems (critical information infrastructure). "
     "Unauthorised access: up to 10 years + fine."),
    ("it-70b", "IT Act 70B CERT-In", ["70b", "cert-in", "cert in report"],
     "IT Act s.70B: CERT-In is the national nodal agency; 2022 Directions "
     "require specified incidents reported within 6 hours. Non-compliance "
     "70B(7): up to 1 year, or fine up to Rs. 1 lakh, or both. Report: cert-in.org.in."),
    ("it-72", "IT Act 72 confidentiality", ["it act 72", "breach of confidentiality"],
     "IT Act s.72: breach of confidentiality/privacy by a person with access. "
     "Up to 2 years, or fine up to Rs. 1 lakh, or both."),
    ("it-72a", "IT Act 72A disclosure", ["72a", "disclosure lawful contract"],
     "IT Act s.72A: disclosure of information in breach of lawful contract. "
     "Penalty up to Rs. 25 lakh, no jail (Jan Vishwas 2023, w.e.f. 30 Nov 2023)."),
    ("it-79", "IT Act 79 safe harbour", ["it act 79", "safe harbour", "intermediary liability"],
     "IT Act s.79: intermediary safe harbour (platform liability protection). "
     "No penalty figure in s.79 — explainer topic, figure invent mat karo."),
    ("it-66a", "IT Act 66A struck down", ["66a", "66a struck down", "shreya singhal"],
     "IT Act s.66A was struck down by the Supreme Court in 2015 (Shreya Singhal "
     "v. Union of India). It is not active law — kabhi current law bolkar mat batao."),
    ("bns-75", "BNS 75 sexual harassment", ["bns 75", "sexual harassment law"],
     "BNS s.75: sexual harassment. Clauses (i)-(iii): up to 3 years rigorous "
     "imprisonment + fine. Clause (iv): up to 1 year + fine. Ek flat figure mat bolo."),
    ("bns-77", "BNS 77 voyeurism", ["bns 77", "voyeurism law"],
     "BNS s.77: voyeurism. First: 1-3 years + fine. Repeat: 3-7 years + fine."),
    ("bns-78", "BNS 78 stalking", ["bns 78", "stalking law"],
     "BNS s.78: stalking, including monitoring electronic communication. "
     "First: up to 3 years + fine. Repeat: up to 5 years + fine."),
    ("bns-79", "BNS 79 insult modesty", ["bns 79", "insult modesty law"],
     "BNS s.79: word/gesture/act intended to insult a woman's modesty or intrude "
     "on privacy. Simple imprisonment up to 3 years + fine (purana IPC 509 1 saal "
     "tha — 1 saal kabhi mat bolo)."),
    ("bns-308", "BNS 308 extortion", ["bns 308", "extortion law", "blackmail law"],
     "BNS s.308: extortion (blackmail demands). 308(2): up to 7 years, or fine, or both."),
    ("bns-316", "BNS 316 breach of trust", ["bns 316", "criminal breach of trust"],
     "BNS s.316: criminal breach of trust. 316(2): up to 5 years, or fine, or both."),
    ("bns-318", "BNS 318 cheating", ["bns 318", "318(4)", "cheating law", "dhokhadhadi law", "scam law saza"],
     "BNS s.318: cheating (dhokhadhadi). 318(4): up to 7 years + fine — scam "
     "videos ki default law line, IT Act 66D ke saath. Report: 1930 / cybercrime.gov.in."),
    ("bns-319", "BNS 319 personation", ["bns 319", "fake profile law", "personation law"],
     "BNS s.319: cheating by personation (fake profile/official). 319(2): up to "
     "5 years, or fine, or both."),
    ("bns-336", "BNS 336 forgery", ["bns 336", "forgery law", "jaali document law"],
     "BNS s.336: forgery. 336(2): up to 2 years/fine/both. 336(3): up to 7 years "
     "+ fine. 336(4): up to 3 years + fine."),
    ("bns-356", "BNS 356 defamation", ["bns 356", "defamation law", "manhani law"],
     "BNS s.356: defamation. 356(2): simple imprisonment up to 2 years, or fine, or both."),
    ("dpdp", "DPDP Act 2023", ["dpdp", "data protection act", "personal data law"],
     "DPDP Act 2023: personal data protection; penalties up to Rs. 250 crore for "
     "serious breaches. DPDP Rules 2025: breach par Data Protection Board ko "
     "without delay aur affected persons ko 72 hours me notify karo. Route Board "
     "hai, 1930 nahi."),
    ("pocso", "POCSO 11/12", ["pocso", "child safety law"],
     "POCSO Act s.11/12: sexual harassment of a child — up to 3 years + fine. "
     "Report: cybercrime.gov.in, Child Helpline 1098, emergency 112."),
    ("copyright", "Copyright Act 63", ["copyright act", "copyright law", "section 63"],
     "Copyright Act s.63: infringement — 6 months to 3 years + fine Rs. 50,000 "
     "to 2 lakh, cognizable and non-bailable. s.63A repeat: 1-3 years + fine "
     "Rs. 1-2 lakh."),
    ("it-rules-2021", "IT Rules 2021", ["it rules 2021", "grievance officer", "platform complaint"],
     "IT Rules 2021: platform Grievance Officer acknowledges in 24 hours, "
     "resolves in 15 days; impersonation complaints in 24 hours; court/government "
     "takedown in 36 hours. In rules ki apni jail/fine nahi hai."),
    ("ecommerce-rules", "E-Commerce Rules 2020", ["e-commerce rules", "consumer complaint", "1915", "e-jagriti"],
     "Consumer Protection (E-Commerce) Rules 2020: grievance officer acknowledges "
     "in 48 hours, redresses within 1 month. Route: grievance officer -> National "
     "Consumer Helpline 1915 -> e-Jagriti. Fake seller paisa lekar gayab = cheating, 1930."),
    ("ncsp-2013", "National Cyber Security Policy 2013", ["ncsp", "cyber security policy 2013"],
     "National Cyber Security Policy 2013 ek policy hai, law nahi — no jail, no "
     "fine. CERT-In aur NCIIPC 24x7 chalte hain."),
]
for _slug, _title, _kw, _content in _LAWS:
    _e("indian-laws", _slug, _title, _kw, _content, _LAW)

# ---------------------------------------------------------- programming
_PROG = "Programming basics pack (starter entries)"
_e("programming", "python-basics", "Python basics",
   ["python basics", "python kya hai", "python seekhna", "python print"],
   "Python basics: print('Hello') output deta hai, x = 10 variable hai, "
   "if/else decision, for/while loop repeat, def se function banta hai. "
   "List [1,2,3] ordered collection hai, dict {'name':'Akash'} key-value hai. "
   "Indentation (space) hi block banata hai — galat indent = IndentationError.", _PROG)
_e("programming", "python-list-dict", "Python list and dict",
   ["python list", "python dict", "python dictionary", "list append"],
   "Python list: nums = [1, 2, 3]; nums.append(4) end me jodta hai, nums[0] "
   "pehla item hai, len(nums) count hai. Dict: user = {'name': 'Akash', 'age': 30}; "
   "user['name'] value deta hai, user.get('city', '-') safe access hai.", _PROG)
_e("programming", "python-function", "Python functions",
   ["python function", "def python", "python return"],
   "Python function: def add(a, b): return a + b — phir add(2, 3) call karne par "
   "5 milega. Default value: def greet(name='dost'): ... Lambda chhota one-line "
   "function hai: square = lambda x: x * x.", _PROG)
_e("programming", "java-basics", "Java basics",
   ["java basics", "java kya hai", "main.java", "java class main", "system.out.println"],
   "Java basics: har program class ke andar hota hai — public class Main { "
   "public static void main(String[] args) { System.out.println('Hello'); } }. "
   "File ka naam class ke naam jaisa hota hai (Main.java). int, double, boolean, "
   "String common types hain. Compile: javac Main.java, run: java Main.", _PROG)
_e("programming", "java-oop", "Java OOP",
   ["java oop", "java object", "java inheritance", "java encapsulation"],
   "Java OOP ke 4 pillar: Encapsulation (data private, getter/setter se access), "
   "Inheritance (class Dog extends Animal), Polymorphism (ek method, alag "
   "behaviour — override), Abstraction (interface/abstract class se sirf zaroori "
   "cheez dikhana). Object class ka instance hota hai: Dog d = new Dog();", _PROG)
_e("programming", "js-basics", "JavaScript basics",
   ["javascript basics", "js kya hai", "javascript variable", "const let"],
   "JavaScript basics: let x = 10 (badal sakta hai), const pi = 3.14 (fixed), "
   "console.log(x) output hai. Function: function add(a, b) { return a + b; } "
   "ya arrow: const add = (a, b) => a + b. === strict equality check karta hai, "
   "== type badal kar compare karta hai — === use karo.", _PROG)
_e("programming", "js-async", "JavaScript async / promises",
   ["javascript async", "promise js", "async await", "fetch api"],
   "JS async: Promise future me milne wala result hai. async/await usi ko seedha "
   "likhne ka tareeka hai: const res = await fetch(url); const data = await "
   "res.json(); try/catch se error pakdo. await sirf async function ke andar chalta hai.", _PROG)
_e("programming", "dsa-basics", "DSA basics",
   ["dsa", "data structure", "algorithm kya hai", "big o", "time complexity"],
   "DSA basics: Data structure data rakhne ka tareeka hai (array, linked list, "
   "stack, queue, tree, graph, hash map), algorithm uspar kaam karne ke steps. "
   "Big-O speed batata hai: O(1) sabse tez, O(n) size ke saath badhta hai, "
   "O(n^2) nested loop — bade input par slow. Pehle array/string, phir hash map, "
   "phir two-pointer aur binary search seekho.", _PROG)
# Existing C/C++ slice joins the programming pack unchanged.
for _topic, (_keywords, _answer) in _CCPP_TOPICS.items():
    _e("programming", _topic.replace(" ", "-"), _topic.title(),
       list(_keywords), _answer, "C/C++ cheat sheets (existing slice)")

# ---------------------------------------------------------------- ai-ml
_AI = "AI/ML basics pack (starter entries)"
_e("ai-ml", "what-is-ai", "What is AI / ML",
   ["ai kya hai", "what is ai", "machine learning kya hai", "ml kya hai", "artificial intelligence"],
   "AI matlab machine ka woh kaam karna jisme insaan ki samajh lagti hai. "
   "Machine Learning uska ek hissa hai: model data se pattern seekhta hai, "
   "rules haath se nahi likhe jaate. Deep Learning neural network ki gehri "
   "layers use karta hai. Zyada achha data = zyada achha model, garbage data "
   "= garbage result.", _AI)
_e("ai-ml", "llm", "Large language models",
   ["llm", "large language model", "chatgpt kaise kaam karta hai", "token kya hai"],
   "LLM (Large Language Model) bahut bade text data par train hota hai aur agla "
   "token (shabd ka tukda) predict karke jawab banata hai. Isliye wo kabhi-kabhi "
   "galat baat bhi confidence se bol sakta hai (hallucination) — important fact "
   "hamesha verify karo. Prompt saaf aur specific doge to jawab behtar milega.", _AI)
_e("ai-ml", "prompt", "Prompt engineering basics",
   ["prompt engineering", "prompt kaise likhe", "achha prompt"],
   "Achha prompt: 1) Role batao ('tum ek teacher ho'), 2) Task saaf likho, "
   "3) Format batao (list/table/2 line), 4) Example do agar ho sake, "
   "5) Limit batao (shabdon ki, bhasha ki). Ek baar me ek kaam maango, "
   "jawab pasand na aaye to prompt sudhaaro, model ko dosh mat do.", _AI)
_e("ai-ml", "ai-agent", "AI agents",
   ["ai agent", "agent kya hai", "ai assistant kaise banta hai"],
   "AI agent sirf jawab nahi deta, kaam bhi karta hai: goal samajhta hai, plan "
   "banata hai, tools (search, code, API) use karta hai, result check karke "
   "aage badhta hai. Achha agent wahi jo apni galti pakde, limit jaane, aur "
   "insaan ki permission bina khatarnak kaam na kare.", _AI)
_e("ai-ml", "ml-types", "Types of machine learning",
   ["supervised learning", "unsupervised learning", "reinforcement learning", "ml types"],
   "ML ke 3 type: Supervised (label wala data — spam ya not-spam), Unsupervised "
   "(bina label pattern — customer groups), Reinforcement (reward/penalty se "
   "seekhna — game khelna). Classification category batata hai, regression "
   "number predict karta hai.", _AI)
_e("ai-ml", "ai-safety", "AI safety basics",
   ["ai safety", "ai ke khatre", "deepfake ai", "ai galat istemal"],
   "AI safety: deepfake, voice cloning aur fake news AI ke galat istemal hain. "
   "Bachav: achanak paisa maangne wali call par callback karo, video/photo ko "
   "dusre source se verify karo, apni awaaz/photo har jagah mat daalo. AI tool "
   "hai — sahi haath me madad, galat haath me hathiyaar.", _AI)

# ---------------------------------------------------------------- study
_STUDY = "Study pack (starter entries)"
_e("study", "study-method", "How to study effectively",
   ["padhai kaise kare", "study tips", "yaad kaise kare", "exam preparation"],
   "Padhai ka tareeka: 1) Chhote session (25 min padho, 5 min break), "
   "2) Padhne ke baad bina dekhe likho/batao (active recall — sabse kaam ka), "
   "3) Ek din, phir 3 din, phir 7 din baad revise karo (spaced repetition), "
   "4) Phone dusre kamre me rakho. Sirf padhna kamzor hai, khud ko test karna "
   "mazboot hai.", _STUDY)
_e("study", "photosynthesis", "Photosynthesis",
   ["photosynthesis", "prakash sanshleshan", "plant khana kaise banata hai"],
   "Photosynthesis: paudha suraj ki roshni, paani aur hawa ki CO2 se apna khana "
   "(glucose) banata hai aur oxygen chhodta hai. Formula: 6CO2 + 6H2O + roshni "
   "-> C6H12O6 + 6O2. Ye patto ke hare hisse chlorophyll me hota hai. Isi "
   "oxygen se hum saans lete hain.", _STUDY)
_e("study", "exam-day", "Exam day habits",
   ["exam day", "pariksha ke din", "exam stress", "exam me ghabrahat"],
   "Exam ke din: raat ko neend poori, subah halka khana, paper milte hi pehle "
   "aasan sawal, har sawal ke number ke hisaab se time baanto, aakhri 10 minute "
   "revision ke liye rakho. Ek sawal par atko mat — chhodkar aage badho, "
   "wapas aa sakte ho.", _STUDY)
_e("study", "maths-practice", "Maths practice",
   ["maths practice", "ganit kaise sudhare", "maths weak hai"],
   "Maths sudharne ka ek hi tareeka hai: roz thode sawal khud solve karo. "
   "Formula ratne se pehle samjho ki aaya kahan se. Galti wale sawal alag copy "
   "me likho aur hafte me ek baar phir karo. Speed baad me aati hai, pehle "
   "sahi tareeka.", _STUDY)

# -------------------------------------------------------- video creation
_VIDEO = "hindi-cyber-safety-video-skill topic-types + workflow"
_e("video-creation", "workflow", "Animated video workflow",
   ["video kaise banaye", "animated video banana", "video workflow", "cartoon video"],
   "Animated video workflow: topic chuno -> fact/law check -> 45-65 second ki "
   "script (hook pehle 3 second me) -> har line ka ek scene -> cartoon character "
   "har scene me same -> voice -> clips/images jodo 1080x1920 -> caption + pin "
   "comment -> upload se pehle khud suno/dekho. Ek video, ek baat — sab kuch "
   "ek me mat ghusao.", _VIDEO)
_e("video-creation", "topic-types", "Video topic types",
   ["video topic types", "kis topic par video", "story study festival motivation video"],
   "Video categories aur unki script spine: Story (moment -> rukawat -> twist -> "
   "seekh), Study (sawal -> samjhaya -> example -> galti -> recap), Festival "
   "(scene -> kahani -> matlab -> shubhkamna), Motivation (girna -> chhota badlav "
   "-> jeet), News (headline -> kya badla -> tumpar asar -> kya karo), History "
   "(date -> ghatna -> natija), Science (hairani -> kaise hota hai -> roz ka "
   "example), Comedy (setup -> badhta hua -> punchline), Cyber-safety (nuksan "
   "-> trick -> law -> 3 niyam -> 1930).", _VIDEO)
_e("video-creation", "caption-pin", "Caption and pin comment",
   ["caption kaise likhe", "pin comment", "video caption"],
   "Caption chhota rakho: pehli line hook, dusri line fayda/seekh, teesri line "
   "action (follow/report). Pin comment me 3 baatein ya sawal rakho jisse log "
   "comment karein. Hashtag 3-5 kaafi hain, zyada bharne se post spam lagta hai.", _VIDEO)
_e("video-creation", "hook", "Video hook first 3 seconds",
   ["video hook", "pehle 3 second", "views kaise badhaye", "retention"],
   "Hook pehle 3 second me faisla karta hai ki viewer rukega ya jayega. Nuksan, "
   "hairani ya sawal se shuru karo: 'Advance gaya, hotel hai hi nahi.' Scene "
   "images har beat par rakho, sirf text board wali slide se log bore hote hain. "
   "Ek line, ek scene, chhota overlay.", _VIDEO)

# ------------------------------------------------------------ motivation
_MOT = "Motivation pack (starter entries)"
_e("motivation", "early-rising", "Subah jaldi uthna",
   ["subah jaldi uthna", "early rising", "jaldi uthne ki aadat", "morning routine"],
   "Subah jaldi uthna motivation se nahi, system se hota hai: 1) Raat ko time "
   "par so jao — jaldi uthna raat se shuru hota hai. 2) Alarm bistar se door "
   "rakho. 3) Uthte hi roshni/paani, phone baad me. 4) Pehle ghante ka kaam "
   "pehle se tay rakho. Ek din me 3 ghante pehle mat utho — har hafte 15 minute "
   "pehle karo, aadat pakki hogi.", _MOT)
_e("motivation", "consistency", "Consistency / roz ka kaam",
   ["consistency", "roz kaam", "discipline", "aadat kaise banaye", "motivation nahi hai"],
   "Motivation aata-jata hai, system roz chalta hai. Chhota target rakho jo "
   "bure din me bhi ho jaye — 10 minute padhai, ek video, 20 push-up. Chain "
   "mat todo: ek din choot jaye to dusre din dugna bojh mat lo, bas wapas "
   "shuru karo. Jeet bade din se nahi, roz ke chhote din se banti hai.", _MOT)
_e("motivation", "failure", "Failure se seekhna",
   ["failure", "fail ho gaya", "haar gaya", "result kharab"],
   "Fail hona rukna nahi hai, data hai: kya galat hua, kya seekha, agli baar "
   "kya alag karoge — teen line likho aur aage badho. Dusro se tulna band karo, "
   "kal wale khud se tulna karo. Jo ruk gaya wahi haara, jo seekh kar chala "
   "wo abhi khel me hai.", _MOT)
_e("motivation", "focus", "Focus / dhyaan",
   ["focus kaise kare", "dhyaan nahi lagta", "distraction", "phone addiction"],
   "Focus ka matlab hai ek samay par ek kaam. Phone silent karke dusre kamre "
   "me, kaam ko 25 minute ke hisso me baanto, shuru karne se pehle likho ki "
   "khatam kya karna hai. Dimaag me bheed ho to kagaz par utaaro — parking lot "
   "banao, ek-ek karke niptao.", _MOT)

# --------------------------------------------------------------- science
_SCI = "Science pack (starter entries)"
_e("science", "sky-blue", "Aasmaan neela kyun hai",
   ["aasmaan neela", "sky blue why", "aakash ka rang"],
   "Aasmaan neela isliye dikhta hai kyunki hawa ke chhote kan suraj ki roshni "
   "ke neele rang ko sabse zyada bikherte hain (Rayleigh scattering). Seedhi "
   "bhasha me: neeli roshni har disha me fail jaati hai, wahi hamari aankh "
   "tak pahunchti hai. Suraj doobte samay roshni ko zyada hawa paar karni "
   "padti hai, neela bikhar jata hai aur laal-narangi bachta hai.", _SCI)
_e("science", "gravity", "Gravity",
   ["gravity", "gurutvakarshan", "cheezein neeche kyun girti hain"],
   "Gravity woh kheench hai jisse badi cheezein chhoti cheezon ko apni taraf "
   "kheenchti hain. Dharti itni badi hai ki hum sab uski taraf khinche rehte "
   "hain — isiliye cheezein neeche girti hain aur chaand dharti ke chaaron "
   "or ghoomta hai. Chaand par gravity dharti ki lagbhag 1/6 hai, isliye "
   "wahan kudna aasan hai.", _SCI)
_e("science", "water-cycle", "Water cycle",
   ["water cycle", "jal chakra", "baarish kaise hoti hai"],
   "Water cycle: suraj ki garmi se samundar/nadi ka paani bhaap banta hai "
   "(evaporation), upar thanda hokar badal banta hai (condensation), baarish "
   "bankar girta hai (precipitation), aur nadiyon se wapas samundar pahunchta "
   "hai. Wahi paani ghumta rehta hai jo karodon saal purana hai.", _SCI)
_e("science", "electricity", "Electricity basics",
   ["electricity", "bijli kaise banti hai", "current voltage"],
   "Bijli electrons ka behna hai. Voltage dabav hai (kitni zor se dhakel raha "
   "hai), current behne ki matra hai (ampere), resistance rukawat hai (ohm). "
   "Formula: V = I x R. Ghar ki bijli AC hai jo disha badalti rehti hai, "
   "battery DC deti hai jo ek disha me behti hai.", _SCI)

# --------------------------------------------------------------- history
_HIST = "History pack (starter entries; figures verified, rounded honestly)"
_e("history", "vijay-diwas", "Vijay Diwas 16 December 1971",
   ["vijay diwas", "16 december 1971", "bangladesh war", "1971 war"],
   "16 December 1971: sirf 13 din ke yuddh ke baad Dhaka me Pakistan ki sena ne "
   "aatmasamarpan kiya, lagbhag 93,000 sainik bandi bane, aur Bangladesh ka "
   "janm hua. Isi jeet ki yaad me har saal 16 December ko Vijay Diwas manaya "
   "jata hai.", _HIST)
_e("history", "independence", "India independence 15 August 1947",
   ["15 august 1947", "independence day", "swatantrata diwas", "azadi kab mili"],
   "15 August 1947 ko Bharat angrezon se aazad hua. 26 January 1950 ko "
   "Samvidhan lagu hua aur Bharat ganatantra bana. Isiliye 15 August "
   "Swatantrata Diwas hai aur 26 January Gantantra Diwas.", _HIST)
_e("history", "constitution", "Indian Constitution basics",
   ["samvidhan", "constitution of india", "26 january 1950", "fundamental rights"],
   "Bharat ka Samvidhan 26 January 1950 ko lagu hua. Isme nagrikon ke "
   "maulik adhikar (Fundamental Rights) diye gaye hain — samanta, swatantrata, "
   "dharm ki aazadi, shoshan ke khilaf adhikar, sanskritik-shaikshik adhikar "
   "aur samvaidhanik upchar. Samvidhan desh ka sabse bada kanoon hai.", _HIST)

# ------------------------------------------------------- festival/culture
_FEST = "Festival pack (starter entries; legend labelled as legend)"
_e("festival-culture", "diwali", "Diwali",
   ["diwali", "deepawali", "diwali kyun manate hain"],
   "Diwali roshni ka tyohar hai — ghar me diye, mithaas aur khushi. Katha hai "
   "ki Bhagwan Ram 14 saal ke vanvaas ke baad Ayodhya laute the aur nagar "
   "diyon se jagmagaya tha. Matlab: andhere par roshni, burai par achhai ki "
   "jeet. Patakho me savdhani rakho, bado-buzurgon aur janwaron ka dhyaan rakho.", _FEST)
_e("festival-culture", "holi", "Holi",
   ["holi", "holi kyun manate hain", "rangon ka tyohar"],
   "Holi rangon ka tyohar hai. Katha hai ki bhakt Prahlad ko aag se koi nuksan "
   "nahi hua aur Holika jal gayi — isiliye pehli raat Holika dahan hota hai, "
   "dusre din rang khelte hain. Matlab: burai par achhai aur sabke saath "
   "khushi baantna. Natural rang use karo, kisi ki marzi bina rang mat lagao.", _FEST)
_e("festival-culture", "eid", "Eid",
   ["eid", "eid ul fitr", "ramzan"],
   "Eid-ul-Fitr Ramzan ke rozo ke baad manayi jati hai — chaand dikhne par "
   "khushi, namaz, mithaas (sewaiyan) aur garibon ko zakat/fitra dena iska "
   "hissa hai. Matlab: sabr, shukr aur baantkar khushi manana.", _FEST)
_e("festival-culture", "christmas", "Christmas",
   ["christmas", "25 december", "santa claus"],
   "Christmas 25 December ko Yeshu Masih ke janm ki khushi me manaya jata hai — "
   "ped sajana, tohfe baantna, parivar ke saath samay. Matlab: prem, daya aur "
   "dene ki khushi. Isi samay fake gift link wale scam bhi badhte hain — "
   "inaam wale link par click mat karo.", _FEST)
_e("festival-culture", "chhath", "Chhath Puja",
   ["chhath", "chhath puja", "surya dev"],
   "Chhath me Surya Dev aur Chhathi Maiya ki puja hoti hai — doobte aur ugte "
   "suraj ko arghya diya jata hai. Kathaon me iska sambandh Ramayan-Mahabharat "
   "kaal se joda jata hai. Matlab: prakriti ke prati kritagyata aur kathin "
   "vrat ka sankalp. Ghaat par bheed me savdhani rakho.", _FEST)

# ------------------------------------------------------ project registry
_PROJ = "Project registry (Akash's own projects; private = name-only)"
_e("project-registry", "sentinelai", "SentinelAI",
   ["sentinelai", "sentinel ai", "mera soc project"],
   "SentinelAI Akash ka AI Security Operations Center (AI-SOC) prototype hai, "
   "Python me bana. Network traffic monitor karta hai, brute force, credential "
   "stuffing, port scan, DDoS aur C2 beaconing detect karta hai, har IP ko "
   "0-100 risk score wajah ke saath deta hai, aur monitor -> throttle -> block "
   "IP khud karta hai. Live dashboard par events, alerts, blocked IPs aur "
   "incident report dikhta hai. Abhi simulated traffic par chalta hai — "
   "working prototype hai, production tool nahi. Repo: "
   "github.com/Master-creox/sentinel-ai-soc", _PROJ)
_e("project-registry", "video-skill", "Hindi animated video skill",
   ["video skill", "hindi cyber safety video skill", "mera video generator"],
   "hindi-cyber-safety-video-skill Akash ka apna agent skill project hai: kisi "
   "bhi topic par Hindi animated moving video — story, study, motivation, "
   "festival, news, cyber-safety — cartoon character, voice, caption aur pin "
   "ke saath. Indian laws ka module legal/scam topic par lagta hai. Repo: "
   "github.com/Master-creox/hindi-cyber-safety-video-skill", _PROJ)
_e("project-registry", "master-creox-api", "Master CreoX API",
   ["master creox api", "ye api", "creox api kya hai"],
   "Master CreoX API Akash ka apna API platform hai: API-key auth scopes ke "
   "saath, password/phishing tools, user accounts, usage tracking, aur built-in "
   "CreoX chat engine jo field-pack knowledge base se jawab deta hai. Ye "
   "Akash ke sare projects ko ek shared brain dene ke liye hai.", _PROJ)
_e("project-registry", "aegis-prime", "Aegis Prime",
   ["aegis prime", "aegis project"],
   "Aegis Prime Akash ka desktop AI HUD project hai (Electron app). Security "
   "manager ki bhumika ke liye socha gaya hai aur Master CreoX API ko apna "
   "brain bana sakta hai.", _PROJ)
_e("project-registry", "creox-tech-labs", "CreoX Tech Labs",
   ["creox tech labs", "youtube channel", "facebook videos"],
   "CreoX Tech Labs Akash ka YouTube channel hai (cybersecurity awareness). "
   "Hindi safety-tip videos Facebook par jaate hain — cartoonish host, images-"
   "heavy style, har video me law aur 1930 reporting line.", _PROJ)
_e("project-registry", "scamshield", "ScamShield",
   ["scamshield", "scam shield", "fake website check"],
   "ScamShield Akash ka project hai jo suspicious website/domain ko check karke "
   "scam risk score deta hai, taaki log fake site par paisa na dein.", _PROJ)
_e("project-registry", "baby-angel", "Baby Angel (private)",
   ["baby angel", "baap project"],
   "Baby Angel Akash ka private project hai. Details share nahi ki jaati — "
   "sirf naam registry me hai.", _PROJ)


# ------------------------------------------------------------- retrieval
def _normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", text.lower())


def _score(entry: KnowledgeEntry, normalized: str, tokens: set[str]) -> int:
    score = 0
    for kw in entry.keywords:
        kw_n = _normalize(kw).strip()
        if not kw_n:
            continue
        if " " in kw_n:
            if kw_n in normalized:
                score += 3
        elif kw_n in tokens:
            score += 2
    title_tokens = set(_normalize(entry.title).split())
    score += len(title_tokens & tokens)
    return score


def search_knowledge(query: str, field: str | None = None,
                     limit: int = 5) -> list[dict]:
    """Ranked retrieval across field packs (or one field).

    Returns entries with score > 0, best first. Deterministic: ties keep
    registration order, so the same query always gives the same result.
    """
    normalized = _normalize(query)
    tokens = set(normalized.split())
    scored = []
    for entry in _ENTRIES:
        if field and entry.field != field:
            continue
        score = _score(entry, normalized, tokens)
        if score > 0:
            scored.append((score, entry))
    scored.sort(key=lambda pair: -pair[0])
    return [
        {"id": e.id, "field": e.field, "title": e.title,
         "content": e.content, "source": e.source, "score": s}
        for s, e in scored[: max(1, min(limit, 20))]
    ]


def best_answer(query: str) -> str | None:
    """Top entry's content when the match is confident, else None.

    Threshold: a phrase keyword (3) or two token keywords (2+2) — a
    single weak token hit is not enough to answer from.
    """
    results = search_knowledge(query, limit=1)
    if results and results[0]["score"] >= 3:
        return results[0]["content"]
    return None


def knowledge_categories() -> list[dict]:
    counts: dict[str, int] = {}
    for entry in _ENTRIES:
        counts[entry.field] = counts.get(entry.field, 0) + 1
    return [
        {"field": field, "description": desc, "entries": counts.get(field, 0)}
        for field, desc in PACKS.items()
    ]


def total_entries() -> int:
    return len(_ENTRIES)
