"""مولّد تلقائياً — مكتبة pdbpp لـ APL.

مكتبة pdbpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdbpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDBPP_FUNCS = {
    "بدب_ارج_ويث_عدد": "pdbpp.ArgWithCount",
    "بدب_افتراضي_إعداد": "pdbpp.DefaultConfig",
    "بدب_افتراضي_إعداد_سيتوب": "pdbpp.DefaultConfig.setup",
    "بدب_افتراضي_إعداد_قبل_ينتيراكتيون_هوك": "pdbpp.DefaultConfig.before_interaction_hook",
    "بدب_بدب": "pdbpp.Pdb",
    "بدب_بدب_إيقاف_هير": "pdbpp.Pdb.stop_here",
    "بدب_بدب_افتراضي": "pdbpp.Pdb.default",
    "بدب_بدب_بارسيلين": "pdbpp.Pdb.parseline",
    "بدب_بدب_بريك_هير": "pdbpp.Pdb.break_here",
    "بدب_بدب_بريلوب": "pdbpp.Pdb.preloop",
    "بدب_بدب_برينت_ستاك_تراك": "pdbpp.Pdb.print_stack_trace",
    "بدب_بدب_برينت_ستاك_ينتري": "pdbpp.Pdb.print_stack_entry",
    "بدب_بدب_برينت_هيدين_فراميس_عدد": "pdbpp.Pdb.print_hidden_frames_count",
    "بدب_بدب_بوستكمد": "pdbpp.Pdb.postcmd",
    "بدب_بدب_تري_إلى_ديكود": "pdbpp.Pdb.try_to_decode",
    "بدب_بدب_تري_إلى_ينكود": "pdbpp.Pdb.try_to_encode",
    "بدب_بدب_جلب_تيرمينال_حجم": "pdbpp.Pdb.get_terminal_size",
    "بدب_بدب_جلب_ستاك": "pdbpp.Pdb.get_stack",
    "بدب_بدب_خطأ": "pdbpp.Pdb.error",
    "بدب_بدب_دو_ب": "pdbpp.Pdb.do_p",
    "بدب_بدب_دو_ب_2": "pdbpp.Pdb.do_pp",
    "بدب_بدب_دو_باست": "pdbpp.Pdb.do_paste",
    "بدب_بدب_دو_بوت": "pdbpp.Pdb.do_put",
    "بدب_بدب_دو_بوتوم": "pdbpp.Pdb.do_bottom",
    "بدب_بدب_دو_توب": "pdbpp.Pdb.do_top",
    "بدب_بدب_دو_د": "pdbpp.Pdb.do_d",
    "بدب_بدب_دو_دون": "pdbpp.Pdb.do_down",
    "بدب_بدب_دو_ديبوج": "pdbpp.Pdb.do_debug",
    "بدب_بدب_دو_ديسبلي": "pdbpp.Pdb.do_display",
    "بدب_بدب_دو_ساورك": "pdbpp.Pdb.do_source",
    "بدب_بدب_دو_ستيكي": "pdbpp.Pdb.do_sticky",
    "بدب_بدب_دو_ف": "pdbpp.Pdb.do_f",
    "بدب_بدب_دو_فرام": "pdbpp.Pdb.do_frame",
    "بدب_بدب_دو_قائمة": "pdbpp.Pdb.do_list",
    "بدب_بدب_دو_ك": "pdbpp.Pdb.do_c",
    "بدب_بدب_دو_كونت": "pdbpp.Pdb.do_cont",
    "بدب_بدب_دو_كونتينوي": "pdbpp.Pdb.do_continue",
    "بدب_بدب_دو_ل": "pdbpp.Pdb.do_l",
    "بدب_بدب_دو_ل_2": "pdbpp.Pdb.do_ll",
    "بدب_بدب_دو_لونجليست": "pdbpp.Pdb.do_longlist",
    "بدب_بدب_دو_هف_قائمة": "pdbpp.Pdb.do_hf_list",
    "بدب_بدب_دو_هف_هيد": "pdbpp.Pdb.do_hf_hide",
    "بدب_بدب_دو_هف_ونهيد": "pdbpp.Pdb.do_hf_unhide",
    "بدب_بدب_دو_هيلب": "pdbpp.Pdb.do_help",
    "بدب_بدب_دو_و": "pdbpp.Pdb.do_u",
    "بدب_بدب_دو_وب": "pdbpp.Pdb.do_up",
    "بدب_بدب_دو_ونديسبلي": "pdbpp.Pdb.do_undisplay",
    "بدب_بدب_دو_يد": "pdbpp.Pdb.do_ed",
    "بدب_بدب_دو_يديت": "pdbpp.Pdb.do_edit",
    "بدب_بدب_دو_ينتيراكت": "pdbpp.Pdb.do_interact",
    "بدب_بدب_دو_ينسبيكت": "pdbpp.Pdb.do_inspect",
    "بدب_بدب_دو_ينسبيكت_ويث_ساورك": "pdbpp.Pdb.do_inspect_with_source",
    "بدب_بدب_ريفريش_ستاك": "pdbpp.Pdb.refresh_stack",
    "بدب_بدب_سيتوب": "pdbpp.Pdb.setup",
    "بدب_بدب_ضبط_تراك": "pdbpp.Pdb.set_trace",
    "بدب_بدب_ضبط_ستيب": "pdbpp.Pdb.set_step",
    "بدب_بدب_ضبط_كونتينوي": "pdbpp.Pdb.set_continue",
    "بدب_بدب_ضبط_كويت": "pdbpp.Pdb.set_quit",
    "بدب_بدب_فورجيت": "pdbpp.Pdb.forget",
    "بدب_بدب_فورمات_ساورك": "pdbpp.Pdb.format_source",
    "بدب_بدب_فورمات_ستاك_ينتري": "pdbpp.Pdb.format_stack_entry",
    "بدب_بدب_كومبليت": "pdbpp.Pdb.complete",
    "بدب_بدب_كومبوت_ستاك": "pdbpp.Pdb.compute_stack",
    "بدب_بدب_ميتا": "pdbpp.PdbMeta",
    "بدب_بدب_ميتا_كاليد_فور_ضبط_تراك": "pdbpp.PdbMeta.called_for_set_trace",
    "بدب_بدب_ميتا_وس_جلوبال_بدب_فور_كلاس": "pdbpp.PdbMeta.use_global_pdb_for_class",
    "بدب_بدب_ميساج": "pdbpp.Pdb.message",
    "بدب_بدب_هل_سكيبيد_مودول": "pdbpp.Pdb.is_skipped_module",
    "بدب_بدب_هيلب_هيدين_فراميس": "pdbpp.Pdb.help_hidden_frames",
    "بدب_بدب_يكسيك_رك_أسطر": "pdbpp.Pdb.execRcLines",
    "بدب_بدب_ينتيراكتيون": "pdbpp.Pdb.interaction",
    "بدب_بدب_ينسور_ملف_كان_اكتب_ونيكود": "pdbpp.Pdb.ensure_file_can_write_unicode",
    "بدب_بريك_عند_سيتاتر": "pdbpp.break_on_setattr",
    "بدب_بم": "pdbpp.pm",
    "بدب_بوست_مورتيم": "pdbpp.post_mortem",
    "بدب_دائماً": "pdbpp.always",
    "بدب_ديسابل": "pdbpp.disable",
    "بدب_رونكال": "pdbpp.runcall",
    "بدب_رونكتكس": "pdbpp.runctx",
    "بدب_رونيفال": "pdbpp.runeval",
    "بدب_ريبيند_جلوبالس": "pdbpp.rebind_globals",
    "بدب_شغّل_2": "pdbpp.run",
    "بدب_ضبط_تراسيكس": "pdbpp.set_tracex",
    "بدب_ضبط_تراك": "pdbpp.set_trace",
    "بدب_ضبط_كولور": "pdbpp.set_color",
    "بدب_كسبم": "pdbpp.xpm",
    "بدب_كلينوب": "pdbpp.cleanup",
    "بدب_مين": "pdbpp.main",
    "بدب_هيديفرام": "pdbpp.hideframe",
    "بدب_ونديفينيد": "pdbpp.Undefined",
    "بدب_يمبورت_فروم_ستدليب": "pdbpp.import_from_stdlib",
    "بدب_ينابل": "pdbpp.enable",
}

PDBPP_CONSTS = {
    "بدب_كليرسكرين": "pdbpp.CLEARSCREEN",
}

IMPORT_MODULES = ['pdbpp']
IMPORT_CHECK = r"(?<![\w.])(?:pdbpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDBPP_HELP = [
    "# pdbpp - مكتبة pdbpp للغة APL",
]

_PDBPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdbpp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDBPP_CONSTS:
        return PDBPP_CONSTS[word]
    if word in PDBPP_FUNCS:
        return PDBPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDBPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDBPP_TOKEN.sub(_pdbpp_replace, text)
