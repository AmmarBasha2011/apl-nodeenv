"""مولّد تلقائياً — مكتبة nodeenv لـ APL.

مكتبة nodeenv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nodeenv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NODEENV_FUNCS = {
    "نودينف_إعداد": "nodeenv.Config",
    "نودينف_إنشاء_لوجير": "nodeenv.create_logger",
    "نودينف_إنشاء_ينفيرونمينت": "nodeenv.create_environment",
    "نودينف_احذف_ينف_بين_فروم_مسار": "nodeenv.remove_env_bin_from_path",
    "نودينف_امسح_اوتبوت": "nodeenv.clear_output",
    "نودينف_انسخ_نود_فروم_بريبويلت": "nodeenv.copy_node_from_prebuilt",
    "نودينف_بارس_ارجس": "nodeenv.parse_args",
    "نودينف_بارس_فيرسيون": "nodeenv.parse_version",
    "نودينف_بارس_نود_مدى": "nodeenv.parse_node_range",
    "نودينف_برينت_كومبليتيون_اكتيون": "nodeenv.PrintCompletionAction",
    "نودينف_برينت_نود_فيرسيونس": "nodeenv.print_node_versions",
    "نودينف_بويلد_نود_فروم_سرك": "nodeenv.build_node_from_src",
    "نودينف_تارفيل_افتح": "nodeenv.tarfile_open",
    "نودينف_جد_سيستيم_نود": "nodeenv.find_system_node",
    "نودينف_جلب_آخر_ستابل_نود_فيرسيون": "nodeenv.get_last_stable_node_version",
    "نودينف_جلب_آخر_لتس_نود_فيرسيون": "nodeenv.get_last_lts_node_version",
    "نودينف_جلب_بروكسي_سيتينجس": "nodeenv.get_proxy_settings",
    "نودينف_جلب_روت_ورل": "nodeenv.get_root_url",
    "نودينف_جلب_نود_بين_ورل": "nodeenv.get_node_bin_url",
    "نودينف_جلب_نود_سرك_ورل": "nodeenv.get_node_src_url",
    "نودينف_جلب_نود_فيرسيونس": "nodeenv.get_node_versions",
    "نودينف_جلب_ينستاليد_نود_فيرسيون": "nodeenv.get_installed_node_version",
    "نودينف_جلب_ينف_دير": "nodeenv.get_env_dir",
    "نودينف_دونلود_نود_سرك": "nodeenv.download_node_src",
    "نودينف_ريبورت_نود_دونلود_خطأ": "nodeenv.report_node_download_error",
    "نودينف_ريسولف_نود_فيرسيون": "nodeenv.resolve_node_version",
    "نودينف_ضبط_بريديكتيفات_هوك": "nodeenv.set_predeactivate_hook",
    "نودينف_طابق_نود_مدى": "nodeenv.match_node_range",
    "نودينف_قسّم_ورل_اوث": "nodeenv.split_url_auth",
    "نودينف_كاليت": "nodeenv.callit",
    "نودينف_كوبيتري": "nodeenv.copytree",
    "نودينف_ماك_بارسير": "nodeenv.make_parser",
    "نودينف_ماك_سيرتيفي_كونتيكست": "nodeenv.make_certifi_context",
    "نودينف_ماك_يكسيكوتابل": "nodeenv.make_executable",
    "نودينف_مكدير": "nodeenv.mkdir",
    "نودينف_مين": "nodeenv.main",
    "نودينف_نود_فيرسيون_فروم_ارجس": "nodeenv.node_version_from_args",
    "نودينف_هل_بيثون_فينف_سكريبت": "nodeenv.is_python_venv_script",
    "نودينف_هل_ريسكف_64": "nodeenv.is_riscv64",
    "نودينف_هل_كس_86_64_موسل": "nodeenv.is_x86_64_musl",
    "نودينف_ورلوبين": "nodeenv.urlopen",
    "نودينف_وريتيفيل": "nodeenv.writefile",
    "نودينف_ينستال_باكاجيس": "nodeenv.install_packages",
    "نودينف_ينستال_فعّل": "nodeenv.install_activate",
    "نودينف_ينستال_نبم": "nodeenv.install_npm",
    "نودينف_ينستال_نبم_وين": "nodeenv.install_npm_win",
    "نودينف_ينستال_نود": "nodeenv.install_node",
    "نودينف_ينستال_نود_ورابيد": "nodeenv.install_node_wrapped",
}

NODEENV_CONSTS = {
    "نودينف_PS1_سيجناتور": "nodeenv.PS1_SIGNATURE",
    "نودينف_SHIM": "nodeenv.SHIM",
    "نودينف_بريديكتيفات_BAT": "nodeenv.PREDEACTIVATE_BAT",
    "نودينف_بريديكتيفات_PS1": "nodeenv.PREDEACTIVATE_PS1",
    "نودينف_بريديكتيفات_SH": "nodeenv.PREDEACTIVATE_SH",
    "نودينف_سيجوين_NODE": "nodeenv.CYGWIN_NODE",
    "نودينف_عطّل_BAT": "nodeenv.DEACTIVATE_BAT",
    "نودينف_فعّل_BAT": "nodeenv.ACTIVATE_BAT",
    "نودينف_فعّل_FISH": "nodeenv.ACTIVATE_FISH",
    "نودينف_فعّل_PS1": "nodeenv.ACTIVATE_PS1",
    "نودينف_فعّل_SH": "nodeenv.ACTIVATE_SH",
}

IMPORT_MODULES = ['nodeenv']
IMPORT_CHECK = r"(?<![\w.])(?:nodeenv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NODEENV_HELP = [
    "# nodeenv - مكتبة nodeenv للغة APL",
]

_NODEENV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nodeenv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NODEENV_CONSTS:
        return NODEENV_CONSTS[word]
    if word in NODEENV_FUNCS:
        return NODEENV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NODEENV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NODEENV_TOKEN.sub(_nodeenv_replace, text)
