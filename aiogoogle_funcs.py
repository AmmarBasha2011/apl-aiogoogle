"""مولّد تلقائياً — مكتبة aiogoogle لـ APL.

مكتبة aiogoogle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiogoogle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOGOOGLE_FUNCS = {
    "يوجوجل_اوث_كريدس_ابي_مفتاح": "aiogoogle.auth.creds.ApiKey",
    "يوجوجل_اوث_كريدس_سيرفيك_اكاونت_كريدس": "aiogoogle.auth.creds.ServiceAccountCreds",
    "يوجوجل_اوث_كريدس_كلينت_كريدس": "aiogoogle.auth.creds.ClientCreds",
    "يوجوجل_اوث_كريدس_وسير_كريدس": "aiogoogle.auth.creds.UserCreds",
    "يوجوجل_اوث_كريدس_يد_توكين": "aiogoogle.auth.creds.IdToken",
    "يوجوجل_اوث_ماناجيرس_ابي_مفتاح_ماناجير": "aiogoogle.auth.managers.ApiKeyManager",
    "يوجوجل_اوث_ماناجيرس_ابي_مفتاح_ماناجير_اوثوريز": "aiogoogle.auth.managers.ApiKeyManager.authorize",
    "يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير": "aiogoogle.auth.managers.OpenIdConnectManager",
    "يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_اوثوريزاتيون_ورل": "aiogoogle.auth.managers.OpenIdConnectManager.authorization_url",
    "يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_بويلد_وسير_كريدس": "aiogoogle.auth.managers.OpenIdConnectManager.build_user_creds",
    "يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_جلب_توكين_معلومات_جوت": "aiogoogle.auth.managers.OpenIdConnectManager.get_token_info_jwt",
    "يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_جلب_وسير_معلومات": "aiogoogle.auth.managers.OpenIdConnectManager.get_user_info",
    "يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_ديكود_اند_فاليدات": "aiogoogle.auth.managers.OpenIdConnectManager.decode_and_validate",
    "يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير": "aiogoogle.auth.managers.ServiceAccountManager",
    "يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير_اوثوريز": "aiogoogle.auth.managers.ServiceAccountManager.authorize",
    "يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير_ديتيكت_افتراضي_كريدس_ساورك": "aiogoogle.auth.managers.ServiceAccountManager.detect_default_creds_source",
    "يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير_ريفريش": "aiogoogle.auth.managers.ServiceAccountManager.refresh",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير": "aiogoogle.auth.managers.Oauth2Manager",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_اوثوريز": "aiogoogle.auth.managers.Oauth2Manager.authorize",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_اوثوريزاتيون_ورل": "aiogoogle.auth.managers.Oauth2Manager.authorization_url",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_اوثوريزيد_فور_ميثود": "aiogoogle.auth.managers.Oauth2Manager.authorized_for_method",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_بويلد_وسير_كريدس": "aiogoogle.auth.managers.Oauth2Manager.build_user_creds",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_جلب_توكين_معلومات": "aiogoogle.auth.managers.Oauth2Manager.get_token_info",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_جلب_مي_معلومات": "aiogoogle.auth.managers.Oauth2Manager.get_me_info",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_ريفريش": "aiogoogle.auth.managers.Oauth2Manager.refresh",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_ريفوك": "aiogoogle.auth.managers.Oauth2Manager.revoke",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_هل_ريدي": "aiogoogle.auth.managers.Oauth2Manager.is_ready",
    "يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_هل_منتهي": "aiogoogle.auth.managers.Oauth2Manager.is_expired",
    "يوجوجل_اوث_وتيلس_إنشاء_سيكريت": "aiogoogle.auth.utils.create_secret",
    "يوجوجل_ريساورك_جوجل_API": "aiogoogle.resource.GoogleAPI",
    "يوجوجل_ريساورك_ريساورك": "aiogoogle.resource.Resource",
    "يوجوجل_ريساورك_ميثود": "aiogoogle.resource.Method",
    "يوجوجل_سيسيونس_ابك_مجرد_سيسيون": "aiogoogle.sessions.abc.AbstractSession",
    "يوجوجل_سيسيونس_ابك_مجرد_سيسيون_سيند": "aiogoogle.sessions.abc.AbstractSession.send",
    "يوجوجل_سيسيونس_يوهتب_سيسيون_يوهتب_سيسيون": "aiogoogle.sessions.aiohttp_session.AiohttpSession",
    "يوجوجل_سيسيونس_يوهتب_سيسيون_يوهتب_سيسيون_أغلق": "aiogoogle.sessions.aiohttp_session.AiohttpSession.close",
    "يوجوجل_سيسيونس_يوهتب_سيسيون_يوهتب_سيسيون_سيند": "aiogoogle.sessions.aiohttp_session.AiohttpSession.send",
    "يوجوجل_فاليدات_أي_فاليداتور": "aiogoogle.validate.any_validator",
    "يوجوجل_فاليدات_اري_فاليداتور": "aiogoogle.validate.array_validator",
    "يوجوجل_فاليدات_بارس_رفك_3339_تاريخ_ووقت": "aiogoogle.validate.parse_rfc3339_datetime",
    "يوجوجل_فاليدات_بولين_فاليداتور": "aiogoogle.validate.boolean_validator",
    "يوجوجل_فاليدات_بيت_فاليداتور": "aiogoogle.validate.byte_validator",
    "يوجوجل_فاليدات_تاريخ_فاليداتور": "aiogoogle.validate.date_validator",
    "يوجوجل_فاليدات_تاريخ_ووقت_فاليداتور": "aiogoogle.validate.datetime_validator",
    "يوجوجل_فاليدات_داوبل_فاليداتور": "aiogoogle.validate.double_validator",
    "يوجوجل_فاليدات_رقم_فاليداتور": "aiogoogle.validate.number_validator",
    "يوجوجل_فاليدات_صحيح_32_فاليداتور": "aiogoogle.validate.int32_validator",
    "يوجوجل_فاليدات_صحيح_64_فاليداتور": "aiogoogle.validate.int64_validator",
    "يوجوجل_فاليدات_عشري_فاليداتور": "aiogoogle.validate.float_validator",
    "يوجوجل_فاليدات_فاليدات": "aiogoogle.validate.validate",
    "يوجوجل_فاليدات_فاليدات_باتيرن": "aiogoogle.validate.validate_pattern",
    "يوجوجل_فاليدات_فاليدات_فورمات": "aiogoogle.validate.validate_format",
    "يوجوجل_فاليدات_فاليدات_كل": "aiogoogle.validate.validate_all",
    "يوجوجل_فاليدات_فاليدات_مدى": "aiogoogle.validate.validate_range",
    "يوجوجل_فاليدات_فاليدات_نوع": "aiogoogle.validate.validate_type",
    "يوجوجل_فاليدات_فاليدات_ينوم": "aiogoogle.validate.validate_enum",
    "يوجوجل_فاليدات_ماك_فاليداتيون_خطأ_مسج": "aiogoogle.validate.make_validation_error_msg",
    "يوجوجل_فاليدات_ماكسيموم_فاليداتور": "aiogoogle.validate.maximum_validator",
    "يوجوجل_فاليدات_مينيموم_فاليداتور": "aiogoogle.validate.minimum_validator",
    "يوجوجل_فاليدات_نص_فاليداتور": "aiogoogle.validate.string_validator",
    "يوجوجل_فاليدات_نول_فاليداتور": "aiogoogle.validate.null_validator",
    "يوجوجل_فاليدات_هاندل_نوع_اند_قيمة_يرورس": "aiogoogle.validate.handle_type_and_value_errors",
    "يوجوجل_فاليدات_وبجيكت_فاليداتور": "aiogoogle.validate.object_validator",
    "يوجوجل_فاليدات_وينت_32_فاليداتور": "aiogoogle.validate.uint32_validator",
    "يوجوجل_فاليدات_وينت_64_فاليداتور": "aiogoogle.validate.uint64_validator",
    "يوجوجل_فاليدات_ينتيجير_فاليداتور": "aiogoogle.validate.integer_validator",
    "يوجوجل_كلينت_يوجوجل": "aiogoogle.client.Aiogoogle",
    "يوجوجل_كلينت_يوجوجل_اس_ابي_مفتاح": "aiogoogle.client.Aiogoogle.as_api_key",
    "يوجوجل_كلينت_يوجوجل_اس_انون": "aiogoogle.client.Aiogoogle.as_anon",
    "يوجوجل_كلينت_يوجوجل_اس_سيرفيك_اكاونت": "aiogoogle.client.Aiogoogle.as_service_account",
    "يوجوجل_كلينت_يوجوجل_اس_وسير": "aiogoogle.client.Aiogoogle.as_user",
    "يوجوجل_كلينت_يوجوجل_ديسكوفير": "aiogoogle.client.Aiogoogle.discover",
    "يوجوجل_كلينت_يوجوجل_سيند": "aiogoogle.client.Aiogoogle.send",
    "يوجوجل_كلينت_يوجوجل_قائمة_ابي": "aiogoogle.client.Aiogoogle.list_api",
    "يوجوجل_موديلس_ريسبونس": "aiogoogle.models.Response",
    "يوجوجل_موديلس_ريسبونس_التالي_باج": "aiogoogle.models.Response.next_page",
    "يوجوجل_موديلس_ريسبونس_ريس_فور_ستاتوس": "aiogoogle.models.Response.raise_for_status",
    "يوجوجل_موديلس_ريسومابل_وبلود": "aiogoogle.models.ResumableUpload",
    "يوجوجل_موديلس_ريكويست": "aiogoogle.models.Request",
    "يوجوجل_موديلس_ريكويست_باتش_ريكويستس": "aiogoogle.models.Request.batch_requests",
    "يوجوجل_موديلس_ريكويست_فروم_ريسبونس": "aiogoogle.models.Request.from_response",
    "يوجوجل_موديلس_ميديا_دونلود": "aiogoogle.models.MediaDownload",
    "يوجوجل_موديلس_ميديا_وبلود": "aiogoogle.models.MediaUpload",
    "يوجوجل_موديلس_ميديا_وبلود_اقرأ_ملف": "aiogoogle.models.MediaUpload.read_file",
    "يوجوجل_موديلس_ميديا_وبلود_شغّل_فاليداتيون": "aiogoogle.models.MediaUpload.run_validation",
    "يوجوجل_موديلس_ميديا_وبلود_يتير_ملف": "aiogoogle.models.MediaUpload.aiter_file",
    "يوجوجل_يكسكس_HTTP_خطأ": "aiogoogle.excs.HTTPError",
    "يوجوجل_يكسكس_اوث_خطأ": "aiogoogle.excs.AuthError",
    "يوجوجل_يكسكس_فاليداتيون_خطأ": "aiogoogle.excs.ValidationError",
    "يوجوجل_يكسكس_يوجوجل_خطأ": "aiogoogle.excs.AiogoogleError",
}

AIOGOOGLE_CONSTS = {
    "يوجوجل_اوث_ماناجيرس_AUTH_CODE_GRANT_TYPE": "aiogoogle.auth.managers.AUTH_CODE_GRANT_TYPE",
    "يوجوجل_اوث_ماناجيرس_AUTH_CODE_ريسبونس_TYPE": "aiogoogle.auth.managers.AUTH_CODE_RESPONSE_TYPE",
    "يوجوجل_اوث_ماناجيرس_GCE_افتراضي_سيرفيك_اكاونت_URL": "aiogoogle.auth.managers.GCE_DEFAULT_SERVICE_ACCOUNT_URL",
    "يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_IP": "aiogoogle.auth.managers.GCE_METADATA_IP",
    "يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_IP_ROOT": "aiogoogle.auth.managers.GCE_METADATA_IP_ROOT",
    "يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_افتراضي_مهلة": "aiogoogle.auth.managers.GCE_METADATA_DEFAULT_TIMEOUT",
    "يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_سيرفير_URI": "aiogoogle.auth.managers.GCE_METADATA_SERVER_URI",
    "يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_فلافور_VALUE": "aiogoogle.auth.managers.GCE_METADATA_FLAVOR_VALUE",
    "يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_فلافور_هيدير": "aiogoogle.auth.managers.GCE_METADATA_FLAVOR_HEADER",
    "يوجوجل_اوث_ماناجيرس_JWT_GRANT_TYPE": "aiogoogle.auth.managers.JWT_GRANT_TYPE",
    "يوجوجل_اوث_ماناجيرس_OOB_ريديريكت_URI": "aiogoogle.auth.managers.OOB_REDIRECT_URI",
    "يوجوجل_اوث_ماناجيرس_TOKEN_INFO_URI": "aiogoogle.auth.managers.TOKEN_INFO_URI",
    "يوجوجل_اوث_ماناجيرس_جوجل_وث2_CERTS_URL": "aiogoogle.auth.managers.GOOGLE_OAUTH2_CERTS_URL",
    "يوجوجل_اوث_ماناجيرس_ريفريش_GRANT_TYPE": "aiogoogle.auth.managers.REFRESH_GRANT_TYPE",
    "يوجوجل_اوث_ماناجيرس_هيبريد_ريسبونس_TYPE": "aiogoogle.auth.managers.HYBRID_RESPONSE_TYPE",
    "يوجوجل_اوث_ماناجيرس_وبينيد_كونفيجس_ديسكوفيري_DOC_URL": "aiogoogle.auth.managers.OPENID_CONFIGS_DISCOVERY_DOC_URL",
    "يوجوجل_اوث_ماناجيرس_وث2_ديسكوفيري_دوكومينت_URL": "aiogoogle.auth.managers.OAUTH2_DISCOVERY_DOCUMENT_URL",
    "يوجوجل_اوث_ماناجيرس_ورلينكوديد_كونتينت_TYPE": "aiogoogle.auth.managers.URLENCODED_CONTENT_TYPE",
    "يوجوجل_سيسيونس_يوهتب_سيسيون_HTTP_PROXY": "aiogoogle.sessions.aiohttp_session.HTTP_PROXY",
    "يوجوجل_كلينت_TYPE_تشيكينج": "aiogoogle.client.TYPE_CHECKING",
    "يوجوجل_كلينت_جوجل_ديسكوفيري_سيرفيك_URL_FMT_V2": "aiogoogle.client.GOOGLE_DISCOVERY_SERVICE_URL_FMT_V2",
    "يوجوجل_موديلس_افتراضي_دونلود_CHUNK_SIZE": "aiogoogle.models.DEFAULT_DOWNLOAD_CHUNK_SIZE",
    "يوجوجل_موديلس_افتراضي_وبلود_CHUNK_SIZE": "aiogoogle.models.DEFAULT_UPLOAD_CHUNK_SIZE",
    "يوجوجل_يكسكس_TYPE_تشيكينج": "aiogoogle.excs.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiogoogle', 'aiogoogle.auth.creds', 'aiogoogle.auth.managers', 'aiogoogle.auth.utils', 'aiogoogle.client', 'aiogoogle.excs', 'aiogoogle.models', 'aiogoogle.resource', 'aiogoogle.sessions.abc', 'aiogoogle.sessions.aiohttp_session', 'aiogoogle.validate']
IMPORT_CHECK = r"(?<![\w.])(?:aiogoogle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOGOOGLE_HELP = [
    "# aiogoogle - مكتبة aiogoogle للغة APL",
]

_AIOGOOGLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiogoogle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOGOOGLE_CONSTS:
        return AIOGOOGLE_CONSTS[word]
    if word in AIOGOOGLE_FUNCS:
        return AIOGOOGLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOGOOGLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOGOOGLE_TOKEN.sub(_aiogoogle_replace, text)
