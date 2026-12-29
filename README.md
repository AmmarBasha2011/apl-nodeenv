Last updated: 2026-12-04

# مكتبة nodeenv للغة APL

مكتبة nodeenv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nodeenv`.

## التثبيت

```
عمار مكتبة تحميل nodeenv
```

أو من داخل مشروعك:

```apl
استورد nodeenv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nodeenv`، فلازم تكون متسطبة:

```
pip install nodeenv
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 48، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نودينف_إعداد` | `nodeenv.Config` | دالة |
| `نودينف_إنشاء_لوجير` | `nodeenv.create_logger` | دالة |
| `نودينف_إنشاء_ينفيرونمينت` | `nodeenv.create_environment` | دالة |
| `نودينف_احذف_ينف_بين_فروم_مسار` | `nodeenv.remove_env_bin_from_path` | دالة |
| `نودينف_امسح_اوتبوت` | `nodeenv.clear_output` | دالة |
| `نودينف_انسخ_نود_فروم_بريبويلت` | `nodeenv.copy_node_from_prebuilt` | دالة |
| `نودينف_بارس_ارجس` | `nodeenv.parse_args` | دالة |
| `نودينف_بارس_فيرسيون` | `nodeenv.parse_version` | دالة |
| `نودينف_بارس_نود_مدى` | `nodeenv.parse_node_range` | دالة |
| `نودينف_برينت_كومبليتيون_اكتيون` | `nodeenv.PrintCompletionAction` | دالة |
| `نودينف_برينت_نود_فيرسيونس` | `nodeenv.print_node_versions` | دالة |
| `نودينف_بويلد_نود_فروم_سرك` | `nodeenv.build_node_from_src` | دالة |
| `نودينف_تارفيل_افتح` | `nodeenv.tarfile_open` | دالة |
| `نودينف_جد_سيستيم_نود` | `nodeenv.find_system_node` | دالة |
| `نودينف_جلب_آخر_ستابل_نود_فيرسيون` | `nodeenv.get_last_stable_node_version` | دالة |
| `نودينف_جلب_آخر_لتس_نود_فيرسيون` | `nodeenv.get_last_lts_node_version` | دالة |
| `نودينف_جلب_بروكسي_سيتينجس` | `nodeenv.get_proxy_settings` | دالة |
| `نودينف_جلب_روت_ورل` | `nodeenv.get_root_url` | دالة |
| `نودينف_جلب_نود_بين_ورل` | `nodeenv.get_node_bin_url` | دالة |
| `نودينف_جلب_نود_سرك_ورل` | `nodeenv.get_node_src_url` | دالة |
| `نودينف_جلب_نود_فيرسيونس` | `nodeenv.get_node_versions` | دالة |
| `نودينف_جلب_ينستاليد_نود_فيرسيون` | `nodeenv.get_installed_node_version` | دالة |
| `نودينف_جلب_ينف_دير` | `nodeenv.get_env_dir` | دالة |
| `نودينف_دونلود_نود_سرك` | `nodeenv.download_node_src` | دالة |
| `نودينف_ريبورت_نود_دونلود_خطأ` | `nodeenv.report_node_download_error` | دالة |
| `نودينف_ريسولف_نود_فيرسيون` | `nodeenv.resolve_node_version` | دالة |
| `نودينف_ضبط_بريديكتيفات_هوك` | `nodeenv.set_predeactivate_hook` | دالة |
| `نودينف_طابق_نود_مدى` | `nodeenv.match_node_range` | دالة |
| `نودينف_قسّم_ورل_اوث` | `nodeenv.split_url_auth` | دالة |
| `نودينف_كاليت` | `nodeenv.callit` | دالة |
| `نودينف_كوبيتري` | `nodeenv.copytree` | دالة |
| `نودينف_ماك_بارسير` | `nodeenv.make_parser` | دالة |
| `نودينف_ماك_سيرتيفي_كونتيكست` | `nodeenv.make_certifi_context` | دالة |
| `نودينف_ماك_يكسيكوتابل` | `nodeenv.make_executable` | دالة |
| `نودينف_مكدير` | `nodeenv.mkdir` | دالة |
| `نودينف_مين` | `nodeenv.main` | دالة |
| `نودينف_نود_فيرسيون_فروم_ارجس` | `nodeenv.node_version_from_args` | دالة |
| `نودينف_هل_بيثون_فينف_سكريبت` | `nodeenv.is_python_venv_script` | دالة |
| `نودينف_هل_ريسكف_64` | `nodeenv.is_riscv64` | دالة |
| `نودينف_هل_كس_86_64_موسل` | `nodeenv.is_x86_64_musl` | دالة |
| `نودينف_ورلوبين` | `nodeenv.urlopen` | دالة |
| `نودينف_وريتيفيل` | `nodeenv.writefile` | دالة |
| `نودينف_ينستال_باكاجيس` | `nodeenv.install_packages` | دالة |
| `نودينف_ينستال_فعّل` | `nodeenv.install_activate` | دالة |
| `نودينف_ينستال_نبم` | `nodeenv.install_npm` | دالة |
| `نودينف_ينستال_نبم_وين` | `nodeenv.install_npm_win` | دالة |
| `نودينف_ينستال_نود` | `nodeenv.install_node` | دالة |
| `نودينف_ينستال_نود_ورابيد` | `nodeenv.install_node_wrapped` | دالة |
| `نودينف_PS1_سيجناتور` | `nodeenv.PS1_SIGNATURE` | ثابت |
| `نودينف_SHIM` | `nodeenv.SHIM` | ثابت |
| `نودينف_بريديكتيفات_BAT` | `nodeenv.PREDEACTIVATE_BAT` | ثابت |
| `نودينف_بريديكتيفات_PS1` | `nodeenv.PREDEACTIVATE_PS1` | ثابت |
| `نودينف_بريديكتيفات_SH` | `nodeenv.PREDEACTIVATE_SH` | ثابت |
| `نودينف_سيجوين_NODE` | `nodeenv.CYGWIN_NODE` | ثابت |
| `نودينف_عطّل_BAT` | `nodeenv.DEACTIVATE_BAT` | ثابت |
| `نودينف_فعّل_BAT` | `nodeenv.ACTIVATE_BAT` | ثابت |
| `نودينف_فعّل_FISH` | `nodeenv.ACTIVATE_FISH` | ثابت |
| `نودينف_فعّل_PS1` | `nodeenv.ACTIVATE_PS1` | ثابت |
| `نودينف_فعّل_SH` | `nodeenv.ACTIVATE_SH` | ثابت |
