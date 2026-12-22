"""مولّد تلقائياً — مكتبة boston_logger لـ APL.

مكتبة boston_logger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boston_logger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOSTON_LOGGER_FUNCS = {
    "مكتبة_إعداد_بل_سيتينجس": "boston_logger.config.BlSettings",
    "مكتبة_إعداد_بل_سيتينجس_ريكونفيجور": "boston_logger.config.BlSettings.reconfigure",
    "مكتبة_ريكويستس_مونكي_باتش_لوجيد_ريكويست": "boston_logger.requests_monkey_patch.logged_request",
    "مكتبة_سينسيتيف_باثس_أضف_ماسك_بروسيسور": "boston_logger.sensitive_paths.add_mask_processor",
    "مكتبة_سينسيتيف_باثس_احذف_ماسك_بروسيسور": "boston_logger.sensitive_paths.remove_mask_processor",
    "مكتبة_سينسيتيف_باثس_سانيتيز_بيانات": "boston_logger.sensitive_paths.sanitize_data",
    "مكتبة_سينسيتيف_باثس_سانيتيز_كويريسترينج": "boston_logger.sensitive_paths.sanitize_querystring",
    "مكتبة_سينسيتيف_باثس_سانيتيز_ورل": "boston_logger.sensitive_paths.sanitize_url",
    "مكتبة_سينسيتيف_باثس_سلسلة_ماسك": "boston_logger.sensitive_paths.chain_mask",
    "مكتبة_سينسيتيف_باثس_سينسيتيف_باثس": "boston_logger.sensitive_paths.SensitivePaths",
    "مكتبة_سينسيتيف_باثس_سينسيتيف_باثس_بروسيس": "boston_logger.sensitive_paths.SensitivePaths.process",
    "مكتبة_كونتيكست_ماناجيرس_ريكويست_ديريكتيون": "boston_logger.context_managers.RequestDirection",
    "مكتبة_كونتيكست_ماناجيرس_ريكويست_سجل_كونتيكست": "boston_logger.context_managers.RequestLogContext",
    "مكتبة_كونتيكست_ماناجيرس_ريكويست_يدج": "boston_logger.context_managers.RequestEdge",
    "مكتبة_كونتيكست_ماناجيرس_سجل_اوتجوينج_ريكويست_يفينت": "boston_logger.context_managers.log_outgoing_request_event",
    "مكتبة_كونتيكست_ماناجيرس_سجل_ينكومينج_ريكويست_يفينت": "boston_logger.context_managers.log_incoming_request_event",
    "مكتبة_كونتيكست_ماناجيرس_سينسيتيف_مسار_ريكويست_كونتيكست": "boston_logger.context_managers.SensitivePathRequestContext",
    "مكتبة_كونتيكست_ماناجيرس_سينسيتيف_مسار_كونتيكست": "boston_logger.context_managers.SensitivePathContext",
    "مكتبة_كونتيكست_ماناجيرس_سينسيتيف_مسار_كونتيكست_جلب_ماسك_ناميس": "boston_logger.context_managers.SensitivePathContext.get_mask_names",
    "مكتبة_كونتيكست_ماناجيرس_كالكولات_ريسبونس_وقت_مس": "boston_logger.context_managers.calculate_response_time_ms",
    "مكتبة_لوجير_جسون_فورماتير": "boston_logger.logger.JsonFormatter",
    "مكتبة_لوجير_جسون_فورماتير_فورمات": "boston_logger.logger.JsonFormatter.format",
    "مكتبة_لوجير_ريكويست_يدج_نهاية_صفّي": "boston_logger.logger.RequestEdgeEndFilter",
    "مكتبة_لوجير_ريكويست_يدج_نهاية_صفّي_صفّي": "boston_logger.logger.RequestEdgeEndFilter.filter",
    "مكتبة_لوجير_سمارت_فورماتير": "boston_logger.logger.SmartFormatter",
    "مكتبة_لوجير_سمارت_فورماتير_فورمات": "boston_logger.logger.SmartFormatter.format",
    "مكتبة_لوجير_سمارت_فورماتير_ليميتيد_حجم_ريبر": "boston_logger.logger.SmartFormatter.limited_size_repr",
    "مكتبة_لوجير_وبجيكت_نوع_ينكودير": "boston_logger.logger.ObjectTypeEncoder",
    "مكتبة_لوجير_وبجيكت_نوع_ينكودير_افتراضي": "boston_logger.logger.ObjectTypeEncoder.default",
    "مكتبة_ميدليوار_ريكويست_ريسبونس_لوجير_ميدليوار": "boston_logger.middleware.RequestResponseLoggerMiddleware",
}

BOSTON_LOGGER_CONSTS = {
    "مكتبة_سينسيتيف_باثس_MASK_نص": "boston_logger.sensitive_paths.MASK_STRING",
}

IMPORT_MODULES = ['boston_logger', 'boston_logger.config', 'boston_logger.context_managers', 'boston_logger.logger', 'boston_logger.middleware', 'boston_logger.requests_monkey_patch', 'boston_logger.sensitive_paths']
IMPORT_CHECK = r"(?<![\w.])(?:boston_logger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOSTON_LOGGER_HELP = [
    "# boston_logger - مكتبة boston_logger للغة APL",
]

_BOSTON_LOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boston_logger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOSTON_LOGGER_CONSTS:
        return BOSTON_LOGGER_CONSTS[word]
    if word in BOSTON_LOGGER_FUNCS:
        return BOSTON_LOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOSTON_LOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOSTON_LOGGER_TOKEN.sub(_boston_logger_replace, text)
