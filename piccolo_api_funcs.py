"""مولّد تلقائياً — مكتبة piccolo_api لـ APL.

مكتبة e2e للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية e2e، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PICCOLO_API_FUNCS = {
    "ي_2_ي_باجيس_MFA_سيتوب_باج": "e2e.pages.MFASetupPage",
    "ي_2_ي_باجيس_MFA_سيتوب_باج_ريجيستير": "e2e.pages.MFASetupPage.register",
    "ي_2_ي_باجيس_MFA_سيتوب_باج_ريسيت": "e2e.pages.MFASetupPage.reset",
    "ي_2_ي_باجيس_ريجيستير_باج": "e2e.pages.RegisterPage",
    "ي_2_ي_باجيس_ريجيستير_باج_ريسيت": "e2e.pages.RegisterPage.reset",
    "ي_2_ي_باجيس_ريجيستير_باج_لوجين": "e2e.pages.RegisterPage.login",
    "ي_2_ي_باجيس_لوجين_باج": "e2e.pages.LoginPage",
    "ي_2_ي_باجيس_لوجين_باج_ريسيت": "e2e.pages.LoginPage.reset",
    "ي_2_ي_باجيس_لوجين_باج_لوجين": "e2e.pages.LoginPage.login",
    "ي_2_ي_تيست_مفا_تيست_مفا_سيجنوب": "e2e.test_mfa.test_mfa_signup",
}

PICCOLO_API_CONSTS = {
    "ي_2_ي_باجيس_باسورد": "e2e.pages.PASSWORD",
    "ي_2_ي_باجيس_وسيرنام": "e2e.pages.USERNAME",
}

IMPORT_MODULES = ['e2e', 'e2e.pages', 'e2e.test_mfa']
IMPORT_CHECK = r"(?<![\w.])(?:e2e)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PICCOLO_API_HELP = [
    "# piccolo_api - مكتبة e2e للغة APL",
]

_PICCOLO_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piccolo_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PICCOLO_API_CONSTS:
        return PICCOLO_API_CONSTS[word]
    if word in PICCOLO_API_FUNCS:
        return PICCOLO_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PICCOLO_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PICCOLO_API_TOKEN.sub(_piccolo_api_replace, text)
