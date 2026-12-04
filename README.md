# مكتبة pdbpp للغة APL

مكتبة pdbpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdbpp`.

## التثبيت

```
عمار مكتبة تحميل pdbpp
```

أو من داخل مشروعك:

```apl
استورد pdbpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdbpp`، فلازم تكون متسطبة:

```
pip install pdbpp
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 92، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بدب_ارج_ويث_عدد` | `pdbpp.ArgWithCount` | دالة |
| `بدب_افتراضي_إعداد` | `pdbpp.DefaultConfig` | دالة |
| `بدب_افتراضي_إعداد_سيتوب` | `pdbpp.DefaultConfig.setup` | دالة |
| `بدب_افتراضي_إعداد_قبل_ينتيراكتيون_هوك` | `pdbpp.DefaultConfig.before_interaction_hook` | دالة |
| `بدب_بدب` | `pdbpp.Pdb` | دالة |
| `بدب_بدب_إيقاف_هير` | `pdbpp.Pdb.stop_here` | دالة |
| `بدب_بدب_افتراضي` | `pdbpp.Pdb.default` | دالة |
| `بدب_بدب_بارسيلين` | `pdbpp.Pdb.parseline` | دالة |
| `بدب_بدب_بريك_هير` | `pdbpp.Pdb.break_here` | دالة |
| `بدب_بدب_بريلوب` | `pdbpp.Pdb.preloop` | دالة |
| `بدب_بدب_برينت_ستاك_تراك` | `pdbpp.Pdb.print_stack_trace` | دالة |
| `بدب_بدب_برينت_ستاك_ينتري` | `pdbpp.Pdb.print_stack_entry` | دالة |
| `بدب_بدب_برينت_هيدين_فراميس_عدد` | `pdbpp.Pdb.print_hidden_frames_count` | دالة |
| `بدب_بدب_بوستكمد` | `pdbpp.Pdb.postcmd` | دالة |
| `بدب_بدب_تري_إلى_ديكود` | `pdbpp.Pdb.try_to_decode` | دالة |
| `بدب_بدب_تري_إلى_ينكود` | `pdbpp.Pdb.try_to_encode` | دالة |
| `بدب_بدب_جلب_تيرمينال_حجم` | `pdbpp.Pdb.get_terminal_size` | دالة |
| `بدب_بدب_جلب_ستاك` | `pdbpp.Pdb.get_stack` | دالة |
| `بدب_بدب_خطأ` | `pdbpp.Pdb.error` | دالة |
| `بدب_بدب_دو_ب` | `pdbpp.Pdb.do_p` | دالة |
| `بدب_بدب_دو_ب_2` | `pdbpp.Pdb.do_pp` | دالة |
| `بدب_بدب_دو_باست` | `pdbpp.Pdb.do_paste` | دالة |
| `بدب_بدب_دو_بوت` | `pdbpp.Pdb.do_put` | دالة |
| `بدب_بدب_دو_بوتوم` | `pdbpp.Pdb.do_bottom` | دالة |
| `بدب_بدب_دو_توب` | `pdbpp.Pdb.do_top` | دالة |
| `بدب_بدب_دو_د` | `pdbpp.Pdb.do_d` | دالة |
| `بدب_بدب_دو_دون` | `pdbpp.Pdb.do_down` | دالة |
| `بدب_بدب_دو_ديبوج` | `pdbpp.Pdb.do_debug` | دالة |
| `بدب_بدب_دو_ديسبلي` | `pdbpp.Pdb.do_display` | دالة |
| `بدب_بدب_دو_ساورك` | `pdbpp.Pdb.do_source` | دالة |
| `بدب_بدب_دو_ستيكي` | `pdbpp.Pdb.do_sticky` | دالة |
| `بدب_بدب_دو_ف` | `pdbpp.Pdb.do_f` | دالة |
| `بدب_بدب_دو_فرام` | `pdbpp.Pdb.do_frame` | دالة |
| `بدب_بدب_دو_قائمة` | `pdbpp.Pdb.do_list` | دالة |
| `بدب_بدب_دو_ك` | `pdbpp.Pdb.do_c` | دالة |
| `بدب_بدب_دو_كونت` | `pdbpp.Pdb.do_cont` | دالة |
| `بدب_بدب_دو_كونتينوي` | `pdbpp.Pdb.do_continue` | دالة |
| `بدب_بدب_دو_ل` | `pdbpp.Pdb.do_l` | دالة |
| `بدب_بدب_دو_ل_2` | `pdbpp.Pdb.do_ll` | دالة |
| `بدب_بدب_دو_لونجليست` | `pdbpp.Pdb.do_longlist` | دالة |
| `بدب_بدب_دو_هف_قائمة` | `pdbpp.Pdb.do_hf_list` | دالة |
| `بدب_بدب_دو_هف_هيد` | `pdbpp.Pdb.do_hf_hide` | دالة |
| `بدب_بدب_دو_هف_ونهيد` | `pdbpp.Pdb.do_hf_unhide` | دالة |
| `بدب_بدب_دو_هيلب` | `pdbpp.Pdb.do_help` | دالة |
| `بدب_بدب_دو_و` | `pdbpp.Pdb.do_u` | دالة |
| `بدب_بدب_دو_وب` | `pdbpp.Pdb.do_up` | دالة |
| `بدب_بدب_دو_ونديسبلي` | `pdbpp.Pdb.do_undisplay` | دالة |
| `بدب_بدب_دو_يد` | `pdbpp.Pdb.do_ed` | دالة |
| `بدب_بدب_دو_يديت` | `pdbpp.Pdb.do_edit` | دالة |
| `بدب_بدب_دو_ينتيراكت` | `pdbpp.Pdb.do_interact` | دالة |
| `بدب_بدب_دو_ينسبيكت` | `pdbpp.Pdb.do_inspect` | دالة |
| `بدب_بدب_دو_ينسبيكت_ويث_ساورك` | `pdbpp.Pdb.do_inspect_with_source` | دالة |
| `بدب_بدب_ريفريش_ستاك` | `pdbpp.Pdb.refresh_stack` | دالة |
| `بدب_بدب_سيتوب` | `pdbpp.Pdb.setup` | دالة |
| `بدب_بدب_ضبط_تراك` | `pdbpp.Pdb.set_trace` | دالة |
| `بدب_بدب_ضبط_ستيب` | `pdbpp.Pdb.set_step` | دالة |
| `بدب_بدب_ضبط_كونتينوي` | `pdbpp.Pdb.set_continue` | دالة |
| `بدب_بدب_ضبط_كويت` | `pdbpp.Pdb.set_quit` | دالة |
| `بدب_بدب_فورجيت` | `pdbpp.Pdb.forget` | دالة |
| `بدب_بدب_فورمات_ساورك` | `pdbpp.Pdb.format_source` | دالة |
| `بدب_بدب_فورمات_ستاك_ينتري` | `pdbpp.Pdb.format_stack_entry` | دالة |
| `بدب_بدب_كومبليت` | `pdbpp.Pdb.complete` | دالة |
| `بدب_بدب_كومبوت_ستاك` | `pdbpp.Pdb.compute_stack` | دالة |
| `بدب_بدب_ميتا` | `pdbpp.PdbMeta` | دالة |
| `بدب_بدب_ميتا_كاليد_فور_ضبط_تراك` | `pdbpp.PdbMeta.called_for_set_trace` | دالة |
| `بدب_بدب_ميتا_وس_جلوبال_بدب_فور_كلاس` | `pdbpp.PdbMeta.use_global_pdb_for_class` | دالة |
| `بدب_بدب_ميساج` | `pdbpp.Pdb.message` | دالة |
| `بدب_بدب_هل_سكيبيد_مودول` | `pdbpp.Pdb.is_skipped_module` | دالة |
| `بدب_بدب_هيلب_هيدين_فراميس` | `pdbpp.Pdb.help_hidden_frames` | دالة |
| `بدب_بدب_يكسيك_رك_أسطر` | `pdbpp.Pdb.execRcLines` | دالة |
| `بدب_بدب_ينتيراكتيون` | `pdbpp.Pdb.interaction` | دالة |
| `بدب_بدب_ينسور_ملف_كان_اكتب_ونيكود` | `pdbpp.Pdb.ensure_file_can_write_unicode` | دالة |
| `بدب_بريك_عند_سيتاتر` | `pdbpp.break_on_setattr` | دالة |
| `بدب_بم` | `pdbpp.pm` | دالة |
| `بدب_بوست_مورتيم` | `pdbpp.post_mortem` | دالة |
| `بدب_دائماً` | `pdbpp.always` | دالة |
| `بدب_ديسابل` | `pdbpp.disable` | دالة |
| `بدب_رونكال` | `pdbpp.runcall` | دالة |
| `بدب_رونكتكس` | `pdbpp.runctx` | دالة |
| `بدب_رونيفال` | `pdbpp.runeval` | دالة |
| `بدب_ريبيند_جلوبالس` | `pdbpp.rebind_globals` | دالة |
| `بدب_شغّل_2` | `pdbpp.run` | دالة |
| `بدب_ضبط_تراسيكس` | `pdbpp.set_tracex` | دالة |
| `بدب_ضبط_تراك` | `pdbpp.set_trace` | دالة |
| `بدب_ضبط_كولور` | `pdbpp.set_color` | دالة |
| `بدب_كسبم` | `pdbpp.xpm` | دالة |
| `بدب_كلينوب` | `pdbpp.cleanup` | دالة |
| `بدب_مين` | `pdbpp.main` | دالة |
| `بدب_هيديفرام` | `pdbpp.hideframe` | دالة |
| `بدب_ونديفينيد` | `pdbpp.Undefined` | دالة |
| `بدب_يمبورت_فروم_ستدليب` | `pdbpp.import_from_stdlib` | دالة |
| `بدب_ينابل` | `pdbpp.enable` | دالة |
| `بدب_كليرسكرين` | `pdbpp.CLEARSCREEN` | ثابت |
