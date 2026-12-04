# مكتبة aiogoogle للغة APL

مكتبة aiogoogle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiogoogle`.

## التثبيت

```
عمار مكتبة تحميل aiogoogle
```

أو من داخل مشروعك:

```apl
استورد aiogoogle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiogoogle`، فلازم تكون متسطبة:

```
pip install aiogoogle
```

## الكلمات اللي بتضيفها

**114 عنصراً عربياً** (الدوال: 90، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوجوجل_اوث_كريدس_ابي_مفتاح` | `aiogoogle.auth.creds.ApiKey` | دالة |
| `يوجوجل_اوث_كريدس_سيرفيك_اكاونت_كريدس` | `aiogoogle.auth.creds.ServiceAccountCreds` | دالة |
| `يوجوجل_اوث_كريدس_كلينت_كريدس` | `aiogoogle.auth.creds.ClientCreds` | دالة |
| `يوجوجل_اوث_كريدس_وسير_كريدس` | `aiogoogle.auth.creds.UserCreds` | دالة |
| `يوجوجل_اوث_كريدس_يد_توكين` | `aiogoogle.auth.creds.IdToken` | دالة |
| `يوجوجل_اوث_ماناجيرس_ابي_مفتاح_ماناجير` | `aiogoogle.auth.managers.ApiKeyManager` | دالة |
| `يوجوجل_اوث_ماناجيرس_ابي_مفتاح_ماناجير_اوثوريز` | `aiogoogle.auth.managers.ApiKeyManager.authorize` | دالة |
| `يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير` | `aiogoogle.auth.managers.OpenIdConnectManager` | دالة |
| `يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_اوثوريزاتيون_ورل` | `aiogoogle.auth.managers.OpenIdConnectManager.authorization_url` | دالة |
| `يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_بويلد_وسير_كريدس` | `aiogoogle.auth.managers.OpenIdConnectManager.build_user_creds` | دالة |
| `يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_جلب_توكين_معلومات_جوت` | `aiogoogle.auth.managers.OpenIdConnectManager.get_token_info_jwt` | دالة |
| `يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_جلب_وسير_معلومات` | `aiogoogle.auth.managers.OpenIdConnectManager.get_user_info` | دالة |
| `يوجوجل_اوث_ماناجيرس_افتح_يد_كونيكت_ماناجير_ديكود_اند_فاليدات` | `aiogoogle.auth.managers.OpenIdConnectManager.decode_and_validate` | دالة |
| `يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير` | `aiogoogle.auth.managers.ServiceAccountManager` | دالة |
| `يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير_اوثوريز` | `aiogoogle.auth.managers.ServiceAccountManager.authorize` | دالة |
| `يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير_ديتيكت_افتراضي_كريدس_ساورك` | `aiogoogle.auth.managers.ServiceAccountManager.detect_default_creds_source` | دالة |
| `يوجوجل_اوث_ماناجيرس_سيرفيك_اكاونت_ماناجير_ريفريش` | `aiogoogle.auth.managers.ServiceAccountManager.refresh` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير` | `aiogoogle.auth.managers.Oauth2Manager` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_اوثوريز` | `aiogoogle.auth.managers.Oauth2Manager.authorize` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_اوثوريزاتيون_ورل` | `aiogoogle.auth.managers.Oauth2Manager.authorization_url` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_اوثوريزيد_فور_ميثود` | `aiogoogle.auth.managers.Oauth2Manager.authorized_for_method` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_بويلد_وسير_كريدس` | `aiogoogle.auth.managers.Oauth2Manager.build_user_creds` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_جلب_توكين_معلومات` | `aiogoogle.auth.managers.Oauth2Manager.get_token_info` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_جلب_مي_معلومات` | `aiogoogle.auth.managers.Oauth2Manager.get_me_info` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_ريفريش` | `aiogoogle.auth.managers.Oauth2Manager.refresh` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_ريفوك` | `aiogoogle.auth.managers.Oauth2Manager.revoke` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_هل_ريدي` | `aiogoogle.auth.managers.Oauth2Manager.is_ready` | دالة |
| `يوجوجل_اوث_ماناجيرس_وث_2_ماناجير_هل_منتهي` | `aiogoogle.auth.managers.Oauth2Manager.is_expired` | دالة |
| `يوجوجل_اوث_وتيلس_إنشاء_سيكريت` | `aiogoogle.auth.utils.create_secret` | دالة |
| `يوجوجل_ريساورك_جوجل_API` | `aiogoogle.resource.GoogleAPI` | دالة |
| `يوجوجل_ريساورك_ريساورك` | `aiogoogle.resource.Resource` | دالة |
| `يوجوجل_ريساورك_ميثود` | `aiogoogle.resource.Method` | دالة |
| `يوجوجل_سيسيونس_ابك_مجرد_سيسيون` | `aiogoogle.sessions.abc.AbstractSession` | دالة |
| `يوجوجل_سيسيونس_ابك_مجرد_سيسيون_سيند` | `aiogoogle.sessions.abc.AbstractSession.send` | دالة |
| `يوجوجل_سيسيونس_يوهتب_سيسيون_يوهتب_سيسيون` | `aiogoogle.sessions.aiohttp_session.AiohttpSession` | دالة |
| `يوجوجل_سيسيونس_يوهتب_سيسيون_يوهتب_سيسيون_أغلق` | `aiogoogle.sessions.aiohttp_session.AiohttpSession.close` | دالة |
| `يوجوجل_سيسيونس_يوهتب_سيسيون_يوهتب_سيسيون_سيند` | `aiogoogle.sessions.aiohttp_session.AiohttpSession.send` | دالة |
| `يوجوجل_فاليدات_أي_فاليداتور` | `aiogoogle.validate.any_validator` | دالة |
| `يوجوجل_فاليدات_اري_فاليداتور` | `aiogoogle.validate.array_validator` | دالة |
| `يوجوجل_فاليدات_بارس_رفك_3339_تاريخ_ووقت` | `aiogoogle.validate.parse_rfc3339_datetime` | دالة |
| `يوجوجل_فاليدات_بولين_فاليداتور` | `aiogoogle.validate.boolean_validator` | دالة |
| `يوجوجل_فاليدات_بيت_فاليداتور` | `aiogoogle.validate.byte_validator` | دالة |
| `يوجوجل_فاليدات_تاريخ_فاليداتور` | `aiogoogle.validate.date_validator` | دالة |
| `يوجوجل_فاليدات_تاريخ_ووقت_فاليداتور` | `aiogoogle.validate.datetime_validator` | دالة |
| `يوجوجل_فاليدات_داوبل_فاليداتور` | `aiogoogle.validate.double_validator` | دالة |
| `يوجوجل_فاليدات_رقم_فاليداتور` | `aiogoogle.validate.number_validator` | دالة |
| `يوجوجل_فاليدات_صحيح_32_فاليداتور` | `aiogoogle.validate.int32_validator` | دالة |
| `يوجوجل_فاليدات_صحيح_64_فاليداتور` | `aiogoogle.validate.int64_validator` | دالة |
| `يوجوجل_فاليدات_عشري_فاليداتور` | `aiogoogle.validate.float_validator` | دالة |
| `يوجوجل_فاليدات_فاليدات` | `aiogoogle.validate.validate` | دالة |
| `يوجوجل_فاليدات_فاليدات_باتيرن` | `aiogoogle.validate.validate_pattern` | دالة |
| `يوجوجل_فاليدات_فاليدات_فورمات` | `aiogoogle.validate.validate_format` | دالة |
| `يوجوجل_فاليدات_فاليدات_كل` | `aiogoogle.validate.validate_all` | دالة |
| `يوجوجل_فاليدات_فاليدات_مدى` | `aiogoogle.validate.validate_range` | دالة |
| `يوجوجل_فاليدات_فاليدات_نوع` | `aiogoogle.validate.validate_type` | دالة |
| `يوجوجل_فاليدات_فاليدات_ينوم` | `aiogoogle.validate.validate_enum` | دالة |
| `يوجوجل_فاليدات_ماك_فاليداتيون_خطأ_مسج` | `aiogoogle.validate.make_validation_error_msg` | دالة |
| `يوجوجل_فاليدات_ماكسيموم_فاليداتور` | `aiogoogle.validate.maximum_validator` | دالة |
| `يوجوجل_فاليدات_مينيموم_فاليداتور` | `aiogoogle.validate.minimum_validator` | دالة |
| `يوجوجل_فاليدات_نص_فاليداتور` | `aiogoogle.validate.string_validator` | دالة |
| `يوجوجل_فاليدات_نول_فاليداتور` | `aiogoogle.validate.null_validator` | دالة |
| `يوجوجل_فاليدات_هاندل_نوع_اند_قيمة_يرورس` | `aiogoogle.validate.handle_type_and_value_errors` | دالة |
| `يوجوجل_فاليدات_وبجيكت_فاليداتور` | `aiogoogle.validate.object_validator` | دالة |
| `يوجوجل_فاليدات_وينت_32_فاليداتور` | `aiogoogle.validate.uint32_validator` | دالة |
| `يوجوجل_فاليدات_وينت_64_فاليداتور` | `aiogoogle.validate.uint64_validator` | دالة |
| `يوجوجل_فاليدات_ينتيجير_فاليداتور` | `aiogoogle.validate.integer_validator` | دالة |
| `يوجوجل_كلينت_يوجوجل` | `aiogoogle.client.Aiogoogle` | دالة |
| `يوجوجل_كلينت_يوجوجل_اس_ابي_مفتاح` | `aiogoogle.client.Aiogoogle.as_api_key` | دالة |
| `يوجوجل_كلينت_يوجوجل_اس_انون` | `aiogoogle.client.Aiogoogle.as_anon` | دالة |
| `يوجوجل_كلينت_يوجوجل_اس_سيرفيك_اكاونت` | `aiogoogle.client.Aiogoogle.as_service_account` | دالة |
| `يوجوجل_كلينت_يوجوجل_اس_وسير` | `aiogoogle.client.Aiogoogle.as_user` | دالة |
| `يوجوجل_كلينت_يوجوجل_ديسكوفير` | `aiogoogle.client.Aiogoogle.discover` | دالة |
| `يوجوجل_كلينت_يوجوجل_سيند` | `aiogoogle.client.Aiogoogle.send` | دالة |
| `يوجوجل_كلينت_يوجوجل_قائمة_ابي` | `aiogoogle.client.Aiogoogle.list_api` | دالة |
| `يوجوجل_موديلس_ريسبونس` | `aiogoogle.models.Response` | دالة |
| `يوجوجل_موديلس_ريسبونس_التالي_باج` | `aiogoogle.models.Response.next_page` | دالة |
| `يوجوجل_موديلس_ريسبونس_ريس_فور_ستاتوس` | `aiogoogle.models.Response.raise_for_status` | دالة |
| `يوجوجل_موديلس_ريسومابل_وبلود` | `aiogoogle.models.ResumableUpload` | دالة |
| `يوجوجل_موديلس_ريكويست` | `aiogoogle.models.Request` | دالة |
| `يوجوجل_موديلس_ريكويست_باتش_ريكويستس` | `aiogoogle.models.Request.batch_requests` | دالة |
| `يوجوجل_موديلس_ريكويست_فروم_ريسبونس` | `aiogoogle.models.Request.from_response` | دالة |
| `يوجوجل_موديلس_ميديا_دونلود` | `aiogoogle.models.MediaDownload` | دالة |
| `يوجوجل_موديلس_ميديا_وبلود` | `aiogoogle.models.MediaUpload` | دالة |
| `يوجوجل_موديلس_ميديا_وبلود_اقرأ_ملف` | `aiogoogle.models.MediaUpload.read_file` | دالة |
| `يوجوجل_موديلس_ميديا_وبلود_شغّل_فاليداتيون` | `aiogoogle.models.MediaUpload.run_validation` | دالة |
| `يوجوجل_موديلس_ميديا_وبلود_يتير_ملف` | `aiogoogle.models.MediaUpload.aiter_file` | دالة |
| `يوجوجل_يكسكس_HTTP_خطأ` | `aiogoogle.excs.HTTPError` | دالة |
| `يوجوجل_يكسكس_اوث_خطأ` | `aiogoogle.excs.AuthError` | دالة |
| `يوجوجل_يكسكس_فاليداتيون_خطأ` | `aiogoogle.excs.ValidationError` | دالة |
| `يوجوجل_يكسكس_يوجوجل_خطأ` | `aiogoogle.excs.AiogoogleError` | دالة |
| `يوجوجل_اوث_ماناجيرس_AUTH_CODE_GRANT_TYPE` | `aiogoogle.auth.managers.AUTH_CODE_GRANT_TYPE` | ثابت |
| `يوجوجل_اوث_ماناجيرس_AUTH_CODE_ريسبونس_TYPE` | `aiogoogle.auth.managers.AUTH_CODE_RESPONSE_TYPE` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_افتراضي_سيرفيك_اكاونت_URL` | `aiogoogle.auth.managers.GCE_DEFAULT_SERVICE_ACCOUNT_URL` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_IP` | `aiogoogle.auth.managers.GCE_METADATA_IP` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_IP_ROOT` | `aiogoogle.auth.managers.GCE_METADATA_IP_ROOT` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_افتراضي_مهلة` | `aiogoogle.auth.managers.GCE_METADATA_DEFAULT_TIMEOUT` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_سيرفير_URI` | `aiogoogle.auth.managers.GCE_METADATA_SERVER_URI` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_فلافور_VALUE` | `aiogoogle.auth.managers.GCE_METADATA_FLAVOR_VALUE` | ثابت |
| `يوجوجل_اوث_ماناجيرس_GCE_ميتاداتا_فلافور_هيدير` | `aiogoogle.auth.managers.GCE_METADATA_FLAVOR_HEADER` | ثابت |
| `يوجوجل_اوث_ماناجيرس_JWT_GRANT_TYPE` | `aiogoogle.auth.managers.JWT_GRANT_TYPE` | ثابت |
| `يوجوجل_اوث_ماناجيرس_OOB_ريديريكت_URI` | `aiogoogle.auth.managers.OOB_REDIRECT_URI` | ثابت |
| `يوجوجل_اوث_ماناجيرس_TOKEN_INFO_URI` | `aiogoogle.auth.managers.TOKEN_INFO_URI` | ثابت |
| `يوجوجل_اوث_ماناجيرس_جوجل_وث2_CERTS_URL` | `aiogoogle.auth.managers.GOOGLE_OAUTH2_CERTS_URL` | ثابت |
| `يوجوجل_اوث_ماناجيرس_ريفريش_GRANT_TYPE` | `aiogoogle.auth.managers.REFRESH_GRANT_TYPE` | ثابت |
| `يوجوجل_اوث_ماناجيرس_هيبريد_ريسبونس_TYPE` | `aiogoogle.auth.managers.HYBRID_RESPONSE_TYPE` | ثابت |
| `يوجوجل_اوث_ماناجيرس_وبينيد_كونفيجس_ديسكوفيري_DOC_URL` | `aiogoogle.auth.managers.OPENID_CONFIGS_DISCOVERY_DOC_URL` | ثابت |
| `يوجوجل_اوث_ماناجيرس_وث2_ديسكوفيري_دوكومينت_URL` | `aiogoogle.auth.managers.OAUTH2_DISCOVERY_DOCUMENT_URL` | ثابت |
| `يوجوجل_اوث_ماناجيرس_ورلينكوديد_كونتينت_TYPE` | `aiogoogle.auth.managers.URLENCODED_CONTENT_TYPE` | ثابت |
| `يوجوجل_سيسيونس_يوهتب_سيسيون_HTTP_PROXY` | `aiogoogle.sessions.aiohttp_session.HTTP_PROXY` | ثابت |
| `يوجوجل_كلينت_TYPE_تشيكينج` | `aiogoogle.client.TYPE_CHECKING` | ثابت |
| `يوجوجل_كلينت_جوجل_ديسكوفيري_سيرفيك_URL_FMT_V2` | `aiogoogle.client.GOOGLE_DISCOVERY_SERVICE_URL_FMT_V2` | ثابت |
| `يوجوجل_موديلس_افتراضي_دونلود_CHUNK_SIZE` | `aiogoogle.models.DEFAULT_DOWNLOAD_CHUNK_SIZE` | ثابت |
| `يوجوجل_موديلس_افتراضي_وبلود_CHUNK_SIZE` | `aiogoogle.models.DEFAULT_UPLOAD_CHUNK_SIZE` | ثابت |
| `يوجوجل_يكسكس_TYPE_تشيكينج` | `aiogoogle.excs.TYPE_CHECKING` | ثابت |
