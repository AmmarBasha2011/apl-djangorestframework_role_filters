"""مولّد تلقائياً — مكتبة djangorestframework_role_filters لـ APL.

مكتبة rest_framework_role_filters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rest_framework_role_filters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGORESTFRAMEWORK_ROLE_FILTERS_FUNCS = {
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي": "rest_framework_role_filters.role_filters.RoleFilter",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_تريجير_صفّي": "rest_framework_role_filters.role_filters.RoleFilter.trigger_filter",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جلب_الويد_اكتيونس": "rest_framework_role_filters.role_filters.RoleFilter.get_allowed_actions",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جلب_سيرياليزير": "rest_framework_role_filters.role_filters.RoleFilter.get_serializer",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جلب_سيرياليزير_كلاس": "rest_framework_role_filters.role_filters.RoleFilter.get_serializer_class",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جلب_كويريسيت": "rest_framework_role_filters.role_filters.RoleFilter.get_queryset",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع": "rest_framework_role_filters.role_filters.RoleFilterGroup",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع_تريجير_صفّي": "rest_framework_role_filters.role_filters.RoleFilterGroup.trigger_filter",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع_جلب_الويد_اكتيونس": "rest_framework_role_filters.role_filters.RoleFilterGroup.get_allowed_actions",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع_جلب_رول_صفّي": "rest_framework_role_filters.role_filters.RoleFilterGroup.get_role_filter",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع_جلب_سيرياليزير": "rest_framework_role_filters.role_filters.RoleFilterGroup.get_serializer",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع_جلب_سيرياليزير_كلاس": "rest_framework_role_filters.role_filters.RoleFilterGroup.get_serializer_class",
    "ريست_فراميورك_رول_فيلتيرس_رول_فيلتيرس_رول_صفّي_جمّع_جلب_كويريسيت": "rest_framework_role_filters.role_filters.RoleFilterGroup.get_queryset",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين": "rest_framework_role_filters.mixins.RoleFilterMixin",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_تشيك_وبجيكت_بيرميسيونس": "rest_framework_role_filters.mixins.RoleFilterMixin.check_object_permissions",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_جلب_رول_صفّي_جمّع": "rest_framework_role_filters.mixins.RoleFilterMixin.get_role_filter_group",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_جلب_رول_فيلتيرس": "rest_framework_role_filters.mixins.RoleFilterMixin.get_role_filters",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_جلب_رول_يد": "rest_framework_role_filters.mixins.RoleFilterMixin.get_role_id",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_جلب_سيرياليزير": "rest_framework_role_filters.mixins.RoleFilterMixin.get_serializer",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_جلب_سيرياليزير_كلاس": "rest_framework_role_filters.mixins.RoleFilterMixin.get_serializer_class",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_جلب_كويريسيت": "rest_framework_role_filters.mixins.RoleFilterMixin.get_queryset",
    "ريست_فراميورك_رول_فيلتيرس_ميكسينس_رول_صفّي_ميكسين_ينيتيال": "rest_framework_role_filters.mixins.RoleFilterMixin.initial",
}

DJANGORESTFRAMEWORK_ROLE_FILTERS_CONSTS = {
}

IMPORT_MODULES = ['rest_framework_role_filters', 'rest_framework_role_filters.mixins', 'rest_framework_role_filters.role_filters']
IMPORT_CHECK = r"(?<![\w.])(?:rest_framework_role_filters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGORESTFRAMEWORK_ROLE_FILTERS_HELP = [
    "# djangorestframework_role_filters - مكتبة rest_framework_role_filters للغة APL",
]

_DJANGORESTFRAMEWORK_ROLE_FILTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _djangorestframework_role_filters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGORESTFRAMEWORK_ROLE_FILTERS_CONSTS:
        return DJANGORESTFRAMEWORK_ROLE_FILTERS_CONSTS[word]
    if word in DJANGORESTFRAMEWORK_ROLE_FILTERS_FUNCS:
        return DJANGORESTFRAMEWORK_ROLE_FILTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGORESTFRAMEWORK_ROLE_FILTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGORESTFRAMEWORK_ROLE_FILTERS_TOKEN.sub(_djangorestframework_role_filters_replace, text)
