"""مولّد تلقائياً — مكتبة tgcodes لـ APL.

مكتبة tgcodes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tgcodes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TGCODES_FUNCS = {
    "تجكوديس_تجكتيبيس_اوث_فيا_باراميتير": "tgcodes.tgctypes.AuthViaParameter",
    "تجكوديس_تجكتيبيس_اوث_فيا_هيدير": "tgcodes.tgctypes.AuthViaHeader",
    "تجكوديس_تجكتيبيس_ديليفيري_ستاتوس": "tgcodes.tgctypes.DeliveryStatus",
    "تجكوديس_تجكتيبيس_ريكويست_ستاتوس": "tgcodes.tgctypes.RequestStatus",
    "تجكوديس_تجكتيبيس_فيريفيكاتيون_ستاتوس": "tgcodes.tgctypes.VerificationStatus",
    "تجكوديس_تجكوديسكور_TG_كوديس_ماناجير": "tgcodes.tgcodescore.TGCodesManager",
    "تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_تشيك_سيند_ابيليتي": "tgcodes.tgcodescore.TGCodesManager.checkSendAbility",
    "تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_تشيك_فيريفيكاتيون_ستاتوس": "tgcodes.tgcodescore.TGCodesManager.checkVerificationStatus",
    "تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_ريفوك_فيريفيكاتيون_ميساج": "tgcodes.tgcodescore.TGCodesManager.revokeVerificationMessage",
    "تجكوديس_تجكوديسكور_TG_كوديس_ماناجير_سيند_فيريفيكاتيون_ميساج": "tgcodes.tgcodescore.TGCodesManager.sendVerificationMessage",
}

TGCODES_CONSTS = {
}

IMPORT_MODULES = ['tgcodes', 'tgcodes.tgcodescore', 'tgcodes.tgctypes']
IMPORT_CHECK = r"(?<![\w.])(?:tgcodes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TGCODES_HELP = [
    "# tgcodes - مكتبة tgcodes للغة APL",
]

_TGCODES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tgcodes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TGCODES_CONSTS:
        return TGCODES_CONSTS[word]
    if word in TGCODES_FUNCS:
        return TGCODES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TGCODES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TGCODES_TOKEN.sub(_tgcodes_replace, text)
