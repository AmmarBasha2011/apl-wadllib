"""مولّد تلقائياً — مكتبة wadllib لـ APL.

مكتبة wadllib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wadllib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WADLLIB_FUNCS = {
    "وادليب_ابليكاتيون_WADL_أساس": "wadllib.application.WADLBase",
    "وادليب_ابليكاتيون_WADL_خطأ": "wadllib.application.WADLError",
    "وادليب_ابليكاتيون_WADL_ريسولفابل_ديفينيتيون": "wadllib.application.WADLResolvableDefinition",
    "وادليب_ابليكاتيون_WADL_ريسولفابل_ديفينيتيون_ريسولف_ديفينيتيون": "wadllib.application.WADLResolvableDefinition.resolve_definition",
    "وادليب_ابليكاتيون_ابليكاتيون": "wadllib.application.Application",
    "وادليب_ابليكاتيون_ابليكاتيون_جلب_ريساورك_حسب_مسار": "wadllib.application.Application.get_resource_by_path",
    "وادليب_ابليكاتيون_ابليكاتيون_جلب_ريساورك_نوع": "wadllib.application.Application.get_resource_type",
    "وادليب_ابليكاتيون_ابليكاتيون_لوكوب_كسمل_يد": "wadllib.application.Application.lookup_xml_id",
    "وادليب_ابليكاتيون_باراميتير": "wadllib.application.Parameter",
    "وادليب_ابليكاتيون_باراميتير_جلب_قيمة": "wadllib.application.Parameter.get_value",
    "وادليب_ابليكاتيون_خيار": "wadllib.application.Option",
    "وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون": "wadllib.application.RepresentationDefinition",
    "وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون_بارامس": "wadllib.application.RepresentationDefinition.params",
    "وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون_باراميتير_ناميس": "wadllib.application.RepresentationDefinition.parameter_names",
    "وادليب_ابليكاتيون_ريبريسينتاتيون_ديفينيتيون_بيند": "wadllib.application.RepresentationDefinition.bind",
    "وادليب_ابليكاتيون_ريساورك": "wadllib.application.Resource",
    "وادليب_ابليكاتيون_ريساورك_باراميتير_ناميس": "wadllib.application.Resource.parameter_names",
    "وادليب_ابليكاتيون_ريساورك_باراميتيرس": "wadllib.application.Resource.parameters",
    "وادليب_ابليكاتيون_ريساورك_بيند": "wadllib.application.Resource.bind",
    "وادليب_ابليكاتيون_ريساورك_جلب_باراميتير": "wadllib.application.Resource.get_parameter",
    "وادليب_ابليكاتيون_ريساورك_جلب_باراميتير_قيمة": "wadllib.application.Resource.get_parameter_value",
    "وادليب_ابليكاتيون_ريساورك_جلب_ريبريسينتاتيون_ديفينيتيون": "wadllib.application.Resource.get_representation_definition",
    "وادليب_ابليكاتيون_ريساورك_جلب_ميثود": "wadllib.application.Resource.get_method",
    "وادليب_ابليكاتيون_ريساورك_نوع": "wadllib.application.ResourceType",
    "وادليب_ابليكاتيون_ريسبونس_ديفينيتيون": "wadllib.application.ResponseDefinition",
    "وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_بيند": "wadllib.application.ResponseDefinition.bind",
    "وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_جلب_باراميتير": "wadllib.application.ResponseDefinition.get_parameter",
    "وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_جلب_باراميتير_قيمة": "wadllib.application.ResponseDefinition.get_parameter_value",
    "وادليب_ابليكاتيون_ريسبونس_ديفينيتيون_جلب_ريبريسينتاتيون_ديفينيتيون": "wadllib.application.ResponseDefinition.get_representation_definition",
    "وادليب_ابليكاتيون_ريكويست_ديفينيتيون": "wadllib.application.RequestDefinition",
    "وادليب_ابليكاتيون_ريكويست_ديفينيتيون_بويلد_ورل": "wadllib.application.RequestDefinition.build_url",
    "وادليب_ابليكاتيون_ريكويست_ديفينيتيون_جلب_ريبريسينتاتيون_ديفينيتيون": "wadllib.application.RequestDefinition.get_representation_definition",
    "وادليب_ابليكاتيون_ريكويست_ديفينيتيون_ريبريسينتاتيون": "wadllib.application.RequestDefinition.representation",
    "وادليب_ابليكاتيون_لينك": "wadllib.application.Link",
    "وادليب_ابليكاتيون_ميثود": "wadllib.application.Method",
    "وادليب_ابليكاتيون_ميثود_بويلد_ريبريسينتاتيون": "wadllib.application.Method.build_representation",
    "وادليب_ابليكاتيون_ميثود_بويلد_ريكويست_ورل": "wadllib.application.Method.build_request_url",
    "وادليب_ابليكاتيون_ميثود_هل_ديسكريبيد_حسب": "wadllib.application.Method.is_described_by",
    "وادليب_ابليكاتيون_نو_باوند_ريبريسينتاتيون_خطأ": "wadllib.application.NoBoundRepresentationError",
    "وادليب_ابليكاتيون_وادل_تاج": "wadllib.application.wadl_tag",
    "وادليب_ابليكاتيون_وادل_كسباث": "wadllib.application.wadl_xpath",
    "وادليب_ابليكاتيون_ونسوبورتيد_ميديا_نوع_خطأ": "wadllib.application.UnsupportedMediaTypeError",
    "وادليب_ابليكاتيون_يملك_باراميتيرس_ميكسين": "wadllib.application.HasParametersMixin",
    "وادليب_ابليكاتيون_يملك_باراميتيرس_ميكسين_بارامس": "wadllib.application.HasParametersMixin.params",
    "وادليب_ابليكاتيون_يملك_باراميتيرس_ميكسين_فاليدات_بارام_قيم": "wadllib.application.HasParametersMixin.validate_param_values",
    "وادليب_يسو_ستربتيم_وقت_زون": "wadllib.iso_strptime.TimeZone",
    "وادليب_يسو_ستربتيم_وقت_زون_دست": "wadllib.iso_strptime.TimeZone.dst",
    "وادليب_يسو_ستربتيم_وقت_زون_وتكوفسيت": "wadllib.iso_strptime.TimeZone.utcoffset",
    "وادليب_يسو_ستربتيم_يسو_ستربتيم": "wadllib.iso_strptime.iso_strptime",
}

WADLLIB_CONSTS = {
    "وادليب_ابليكاتيون_NS_MAP": "wadllib.application.NS_MAP",
    "وادليب_ابليكاتيون_XML_ستشيما_NS_URI": "wadllib.application.XML_SCHEMA_NS_URI",
}

IMPORT_MODULES = ['wadllib', 'wadllib.application', 'wadllib.iso_strptime']
IMPORT_CHECK = r"(?<![\w.])(?:wadllib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WADLLIB_HELP = [
    "# wadllib - مكتبة wadllib للغة APL",
]

_WADLLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wadllib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WADLLIB_CONSTS:
        return WADLLIB_CONSTS[word]
    if word in WADLLIB_FUNCS:
        return WADLLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WADLLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WADLLIB_TOKEN.sub(_wadllib_replace, text)
