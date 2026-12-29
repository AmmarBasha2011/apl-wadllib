Last updated: 2026-12-05

# مكتبة wadllib للغة APL

مكتبة wadllib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wadllib`.

## التثبيت

```
عمار مكتبة تحميل wadllib
```

أو من داخل مشروعك:

```apl
استورد wadllib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wadllib`، فلازم تكون متسطبة:

```
pip install wadllib
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 49، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وادليب_ابليكاتيون_WADL_أساس` | `wadllib.application.WADLBase` | دالة |
| `وادليب_ابليكاتيون_WADL_خطأ` | `wadllib.application.WADLError` | دالة |
| `وادليب_ابليكاتيون_WADL_ريسولفابل_ديفينيتيون` | `wadllib.application.WADLResolvableDefinition` | دالة |
| `وادليب_ابليكاتيون_WADL_ريسولفابل_ديفينيتيون_ريسولف_ديفينيتيون` | `wadllib.application.WADLResolvableDefinition.resolve_definition` | دالة |
| `وادليب_ابليكاتيون_ابليكاتيون` | `wadllib.application.Application` | دالة |
| `وادليب_ابليكاتيون_ابليكاتيون_جلب_ريساورك_حسب_مسار` | `wadllib.application.Application.get_resource_by_path` | دالة |
| `وادليب_ابليكاتيون_ابليكاتيون_جلب_ريساورك_نوع` | `wadllib.application.Application.get_resource_type` | دالة |
| `وادليب_ابليكاتيون_ابليكاتيون_لوكوب_كسمل_يد` | `wadllib.application.Application.lookup_xml_id` | دالة |
| `وادليب_ابليكاتيون_باراميتير` | `wadllib.application.Parameter` | دالة |
| `وادليب_ابليكاتيون_باراميتير_جلب_قيمة` | `wadllib.application.Parameter.get_value` | دالة |
| `وادليب_ابليكاتيون_خيار` | `wadllib.application.Option` | دالة |
| `وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون` | `wadllib.application.RepresentationDefinition` | دالة |
| `وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون_بارامس` | `wadllib.application.RepresentationDefinition.params` | دالة |
| `وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون_باراميتير_ناميس` | `wadllib.application.RepresentationDefinition.parameter_names` | دالة |
| `وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون_بيند` | `wadllib.application.RepresentationDefinition.bind` | دالة |
| `وادليب_ابليكاتيون_ريساورك` | `wadllib.application.Resource` | دالة |
| `وادليب_ابليكاتيون_ريساورك_باراميتير_ناميس` | `wadllib.application.Resource.parameter_names` | دالة |
| `وادليب_ابليكاتيون_ريساورك_باراميتيرس` | `wadllib.application.Resource.parameters` | دالة |
| `وادليب_ابليكاتيون_ريساورك_بيند` | `wadllib.application.Resource.bind` | دالة |
| `وادليب_ابليكاتيون_ريساورك_جلب_باراميتير` | `wadllib.application.Resource.get_parameter` | دالة |
| `وادليب_ابليكاتيون_ريساورك_جلب_باراميتير_قيمة` | `wadllib.application.Resource.get_parameter_value` | دالة |
| `وادليب_ابليكاتيون_ريساورك_جلب_ريبريسينتاتيون_ديفينيتيون` | `wadllib.application.Resource.get_representation_definition` | دالة |
| `وادليب_ابليكاتيون_ريساورك_جلب_ميثود` | `wadllib.application.Resource.get_method` | دالة |
| `وادليب_ابليكاتيون_ريساورك_نوع` | `wadllib.application.ResourceType` | دالة |
| `وادليب_ابليكاتيون_ريسبونس_ديفينيتيون` | `wadllib.application.ResponseDefinition` | دالة |
| `وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_بيند` | `wadllib.application.ResponseDefinition.bind` | دالة |
| `وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_جلب_باراميتير` | `wadllib.application.ResponseDefinition.get_parameter` | دالة |
| `وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_جلب_باراميتير_قيمة` | `wadllib.application.ResponseDefinition.get_parameter_value` | دالة |
| `وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_جلب_ريبريسينتاتيون_ديفينيتيون` | `wadllib.application.ResponseDefinition.get_representation_definition` | دالة |
| `وادليب_ابليكاتيون_ريكويست_ديفينيتيون` | `wadllib.application.RequestDefinition` | دالة |
| `وادليب_ابليكاتيون_ريكويست_ديفينيتيون_بويلد_ورل` | `wadllib.application.RequestDefinition.build_url` | دالة |
| `وادليب_ابليكاتيون_ريكويست_ديفينيتيون_جلب_ريبريسينتاتيون_ديفينيتيون` | `wadllib.application.RequestDefinition.get_representation_definition` | دالة |
| `وادليب_ابليكاتيون_ريكويست_ديفينيتيون_ريبريسينتاتيون` | `wadllib.application.RequestDefinition.representation` | دالة |
| `وادليب_ابليكاتيون_لينك` | `wadllib.application.Link` | دالة |
| `وادليب_ابليكاتيون_ميثود` | `wadllib.application.Method` | دالة |
| `وادليب_ابليكاتيون_ميثود_بويلد_ريبريسينتاتيون` | `wadllib.application.Method.build_representation` | دالة |
| `وادليب_ابليكاتيون_ميثود_بويلد_ريكويست_ورل` | `wadllib.application.Method.build_request_url` | دالة |
| `وادليب_ابليكاتيون_ميثود_هل_ديسكريبيد_حسب` | `wadllib.application.Method.is_described_by` | دالة |
| `وادليب_ابليكاتيون_نو_باوند_ريبريسينتاتيون_خطأ` | `wadllib.application.NoBoundRepresentationError` | دالة |
| `وادليب_ابليكاتيون_وادل_تاج` | `wadllib.application.wadl_tag` | دالة |
| `وادليب_ابليكاتيون_وادل_كسباث` | `wadllib.application.wadl_xpath` | دالة |
| `وادليب_ابليكاتيون_ونسوبورتيد_ميديا_نوع_خطأ` | `wadllib.application.UnsupportedMediaTypeError` | دالة |
| `وادليب_ابليكاتيون_يملك_باراميتيرس_ميكسين` | `wadllib.application.HasParametersMixin` | دالة |
| `وادليب_ابليكاتيون_يملك_باراميتيرس_ميكسين_بارامس` | `wadllib.application.HasParametersMixin.params` | دالة |
| `وادليب_ابليكاتيون_يملك_باراميتيرس_ميكسين_فاليدات_بارام_قيم` | `wadllib.application.HasParametersMixin.validate_param_values` | دالة |
| `وادليب_يسو_ستربتيم_وقت_زون` | `wadllib.iso_strptime.TimeZone` | دالة |
| `وادليب_يسو_ستربتيم_وقت_زون_دست` | `wadllib.iso_strptime.TimeZone.dst` | دالة |
| `وادليب_يسو_ستربتيم_وقت_زون_وتكوفسيت` | `wadllib.iso_strptime.TimeZone.utcoffset` | دالة |
| `وادليب_يسو_ستربتيم_يسو_ستربتيم` | `wadllib.iso_strptime.iso_strptime` | دالة |
| `وادليب_ابليكاتيون_NS_MAP` | `wadllib.application.NS_MAP` | ثابت |
| `وادليب_ابليكاتيون_XML_ستشيما_NS_URI` | `wadllib.application.XML_SCHEMA_NS_URI` | ثابت |
