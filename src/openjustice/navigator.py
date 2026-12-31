"""Deterministic routing over pre-approved demo text, not legal advice."""
from copy import deepcopy

UNDP_REPORT = "https://www.undp.org/egypt/publications/evaluation-report-human-rights-and-gender-perspective-establishing-legal-aid-offices-and-upgrading-dispute-settlement-offices"
UNDP_STORY = "https://www.undp.org/egypt/stories/legal-aid-offices-justice-all-grandmothers-fight-her-grandsons-rights"
UN_SDG = "https://sdgs.un.org/goals/goal16"
LANGUAGES = ("ar", "en")
TOPICS = ("family", "other", "uncertain")
COPY = {
    "en": {
        "family": {
            "title": "Ask a family legal aid professional",
            "summary": "Egypt has a network of legal aid offices in family courts. A trained professional can explain the services available and whether they address your situation.",
            "steps": ["Ask a local family court or its legal aid office for current information about available services.", "Ask a qualified professional about next steps and whether any time-sensitive action is needed.", "Keep any personal documents private until you are speaking with an authorized professional."],
            "source": {"label": "UNDP — context on family legal aid", "url": UNDP_STORY},
        },
        "other": {
            "title": "Ask a qualified legal professional",
            "summary": "This prototype does not cover non-family legal matters. A qualified professional or appropriate public service can help identify the relevant procedure.",
            "steps": ["Seek verified local legal assistance.", "Ask the professional to confirm the relevant institution, procedure and any deadlines."],
            "source": {"label": "UN — access to justice goal (general context)", "url": UN_SDG},
        },
        "uncertain": {
            "title": "Start with a human consultation",
            "summary": "If you are unsure what type of legal issue you have, a qualified human professional can help identify the right service.",
            "steps": ["Ask a trusted legal aid professional about available support.", "Do not assume a particular court or procedure applies until a professional confirms it."],
            "source": {"label": "UN — access to justice goal (general context)", "url": UN_SDG},
        },
        "urgent": {
            "title": "Safety and urgent human assistance",
            "summary": "If there is immediate danger, seek help from local emergency services if it is safe to do so. If a legal deadline or other urgent concern may apply, seek qualified human assistance promptly.",
            "steps": ["Use a safe device and reach an appropriate human service.", "Do not wait for this demonstration to determine your rights or deadlines."],
            "source": None,
        },
        "notice": "Educational demonstration only. Not legal advice, an eligibility decision, an emergency service or an official directory.",
    },
    "ar": {
        "family": {
            "title": "استعن بمختص في المساعدة القانونية لشؤون الأسرة",
            "summary": "توجد في مصر مكاتب للمساعدة القانونية بمحاكم الأسرة. ويمكن لمختص توضيح الخدمات المتاحة وما إذا كانت تتناسب مع احتياجك.",
            "steps": ["استفسر من محكمة الأسرة أو مكتب المساعدة القانونية التابع لها عن الخدمات المتاحة حاليًا.", "اطلب من مختص مؤهل توضيح الخطوة التالية وما إذا كان هناك إجراء عاجل.", "احتفظ بمستنداتك الشخصية ولا تقدمها إلا لمختص مصرح له."],
            "source": {"label": "البرنامج الإنمائي للأمم المتحدة — سياق المساعدة القانونية للأسرة", "url": UNDP_STORY},
        },
        "other": {
            "title": "استعن بمختص قانوني مؤهل",
            "summary": "لا يغطي هذا النموذج الأولي المسائل القانونية خارج نطاق الأسرة. ويمكن لمختص أو جهة عامة مناسبة مساعدتك في تحديد الإجراء الملائم.",
            "steps": ["ابحث عن مساعدة قانونية محلية موثوقة.", "اطلب من المختص التحقق من الجهة والإجراء وأي مواعيد واجبة المراعاة."],
            "source": {"label": "الأمم المتحدة — هدف الوصول إلى العدالة (سياق عام)", "url": UN_SDG},
        },
        "uncertain": {
            "title": "ابدأ باستشارة بشرية",
            "summary": "إذا لم تكن متأكدًا من نوع المسألة القانونية، فيمكن لمختص مؤهل مساعدتك في تحديد الخدمة المناسبة.",
            "steps": ["استفسر من مختص موثوق في المساعدة القانونية عن الدعم المتاح.", "لا تفترض اختصاص محكمة أو وجوب إجراء معين قبل التحقق مع مختص."],
            "source": {"label": "الأمم المتحدة — هدف الوصول إلى العدالة (سياق عام)", "url": UN_SDG},
        },
        "urgent": {
            "title": "السلامة والمساعدة البشرية العاجلة",
            "summary": "إذا كنت تواجه خطرًا مباشرًا، اطلب مساعدة خدمات الطوارئ المحلية إن كان ذلك آمنًا. وإذا كان هناك ميعاد قانوني محتمل أو ظرف عاجل، اطلب مساعدة بشرية مؤهلة دون تأخير.",
            "steps": ["استخدم جهازًا آمنًا وتواصل مع جهة بشرية مناسبة.", "لا تنتظر نتيجة هذا النموذج لتحديد حقوقك أو مواعيدك."],
            "source": None,
        },
        "notice": "نموذج تعليمي تجريبي فقط؛ ليس استشارة قانونية أو قرار أهلية أو خدمة طوارئ أو دليلًا رسميًا للجهات.",
    },
}

def navigate(language: str, topic: str, urgent: bool) -> dict:
    """Return a bounded referral suggestion. Reject unrecognized inputs."""
    if type(language) is not str or language not in LANGUAGES:
        raise ValueError("Unsupported language.")
    if type(topic) is not str or topic not in TOPICS:
        raise ValueError("Unsupported topic.")
    if type(urgent) is not bool:
        raise ValueError("Urgency must be a boolean.")
    route = "urgent" if urgent else topic
    return {
        "route": route,
        "language": language,
        "human_review_required": True,
        "notice": COPY[language]["notice"],
        **deepcopy(COPY[language][route]),
    }

def evaluate(payload: dict) -> dict:
    if type(payload) is not dict or set(payload) != {"language", "topic", "urgent"}:
        raise ValueError("Only language, topic and urgent are accepted.")
    return navigate(payload["language"], payload["topic"], payload["urgent"])
