Last updated: 2026-12-22

# مكتبة boston_logger للغة APL

مكتبة boston_logger للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `boston_logger`.

## التثبيت

```
عمار مكتبة تحميل boston_logger
```

أو من داخل مشروعك:

```apl
استورد boston_logger
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `boston_logger`، فلازم تكون متسطبة:

```
pip install boston-logger
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 30، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_بل_سيتينجس` | `boston_logger.config.BlSettings` | دالة |
| `مكتبة_إعداد_بل_سيتينجس_ريكونفيجور` | `boston_logger.config.BlSettings.reconfigure` | دالة |
| `مكتبة_ريكويستس_مونكي_باتش_لوجيد_ريكويست` | `boston_logger.requests_monkey_patch.logged_request` | دالة |
| `مكتبة_سينسيتيف_باثس_أضف_ماسك_بروسيسور` | `boston_logger.sensitive_paths.add_mask_processor` | دالة |
| `مكتبة_سينسيتيف_باثس_احذف_ماسك_بروسيسور` | `boston_logger.sensitive_paths.remove_mask_processor` | دالة |
| `مكتبة_سينسيتيف_باثس_سانيتيز_بيانات` | `boston_logger.sensitive_paths.sanitize_data` | دالة |
| `مكتبة_سينسيتيف_باثس_سانيتيز_كويريسترينج` | `boston_logger.sensitive_paths.sanitize_querystring` | دالة |
| `مكتبة_سينسيتيف_باثس_سانيتيز_ورل` | `boston_logger.sensitive_paths.sanitize_url` | دالة |
| `مكتبة_سينسيتيف_باثس_سلسلة_ماسك` | `boston_logger.sensitive_paths.chain_mask` | دالة |
| `مكتبة_سينسيتيف_باثس_سينسيتيف_باثس` | `boston_logger.sensitive_paths.SensitivePaths` | دالة |
| `مكتبة_سينسيتيف_باثس_سينسيتيف_باثس_بروسيس` | `boston_logger.sensitive_paths.SensitivePaths.process` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_ريكويست_ديريكتيون` | `boston_logger.context_managers.RequestDirection` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_ريكويست_سجل_كونتيكست` | `boston_logger.context_managers.RequestLogContext` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_ريكويست_يدج` | `boston_logger.context_managers.RequestEdge` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_سجل_اوتجوينج_ريكويست_يفينت` | `boston_logger.context_managers.log_outgoing_request_event` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_سجل_ينكومينج_ريكويست_يفينت` | `boston_logger.context_managers.log_incoming_request_event` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_سينسيتيف_مسار_ريكويست_كونتيكست` | `boston_logger.context_managers.SensitivePathRequestContext` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_سينسيتيف_مسار_كونتيكست` | `boston_logger.context_managers.SensitivePathContext` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_سينسيتيف_مسار_كونتيكست_جلب_ماسك_ناميس` | `boston_logger.context_managers.SensitivePathContext.get_mask_names` | دالة |
| `مكتبة_كونتيكست_ماناجيرس_كالكولات_ريسبونس_وقت_مس` | `boston_logger.context_managers.calculate_response_time_ms` | دالة |
| `مكتبة_لوجير_جسون_فورماتير` | `boston_logger.logger.JsonFormatter` | دالة |
| `مكتبة_لوجير_جسون_فورماتير_فورمات` | `boston_logger.logger.JsonFormatter.format` | دالة |
| `مكتبة_لوجير_ريكويست_يدج_نهاية_صفّي` | `boston_logger.logger.RequestEdgeEndFilter` | دالة |
| `مكتبة_لوجير_ريكويست_يدج_نهاية_صفّي_صفّي` | `boston_logger.logger.RequestEdgeEndFilter.filter` | دالة |
| `مكتبة_لوجير_سمارت_فورماتير` | `boston_logger.logger.SmartFormatter` | دالة |
| `مكتبة_لوجير_سمارت_فورماتير_فورمات` | `boston_logger.logger.SmartFormatter.format` | دالة |
| `مكتبة_لوجير_سمارت_فورماتير_ليميتيد_حجم_ريبر` | `boston_logger.logger.SmartFormatter.limited_size_repr` | دالة |
| `مكتبة_لوجير_وبجيكت_نوع_ينكودير` | `boston_logger.logger.ObjectTypeEncoder` | دالة |
| `مكتبة_لوجير_وبجيكت_نوع_ينكودير_افتراضي` | `boston_logger.logger.ObjectTypeEncoder.default` | دالة |
| `مكتبة_ميدليوار_ريكويست_ريسبونس_لوجير_ميدليوار` | `boston_logger.middleware.RequestResponseLoggerMiddleware` | دالة |
| `مكتبة_سينسيتيف_باثس_MASK_نص` | `boston_logger.sensitive_paths.MASK_STRING` | ثابت |
