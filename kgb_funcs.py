"""مولّد تلقائياً — مكتبة kgb لـ APL.

مكتبة kgb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kgb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KGB_FUNCS = {
    "كجب_اجينسي_سبي_اجينسي": "kgb.agency.SpyAgency",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_ريتورنيد": "kgb.agency.SpyAgency.assertSpyLastReturned",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_ريتورنيد_2": "kgb.agency.SpyAgency.assert_spy_last_returned",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_ريسيد": "kgb.agency.SpyAgency.assertSpyLastRaised",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_ريسيد_2": "kgb.agency.SpyAgency.assert_spy_last_raised",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_ريسيد_ميساج": "kgb.agency.SpyAgency.assertSpyLastRaisedMessage",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_ريسيد_ميساج_2": "kgb.agency.SpyAgency.assert_spy_last_raised_message",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_كاليد_ويث": "kgb.agency.SpyAgency.assertSpyLastCalledWith",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_آخر_كاليد_ويث_2": "kgb.agency.SpyAgency.assert_spy_last_called_with",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_استدعاء_عدد": "kgb.agency.SpyAgency.assertSpyCallCount",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_استدعاء_عدد_2": "kgb.agency.SpyAgency.assert_spy_call_count",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_ريتورنيد": "kgb.agency.SpyAgency.assertSpyReturned",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_ريتورنيد_2": "kgb.agency.SpyAgency.assert_spy_returned",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_ريسيد": "kgb.agency.SpyAgency.assertSpyRaised",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_ريسيد_2": "kgb.agency.SpyAgency.assert_spy_raised",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_ريسيد_ميساج": "kgb.agency.SpyAgency.assertSpyRaisedMessage",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_ريسيد_ميساج_2": "kgb.agency.SpyAgency.assert_spy_raised_message",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد": "kgb.agency.SpyAgency.assertSpyCalled",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_2": "kgb.agency.SpyAgency.assert_spy_called",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_ونك": "kgb.agency.SpyAgency.assertSpyCalledOnce",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_ونك_2": "kgb.agency.SpyAgency.assert_spy_called_once",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_ونك_ويث": "kgb.agency.SpyAgency.assertSpyCalledOnceWith",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_ونك_ويث_2": "kgb.agency.SpyAgency.assert_spy_called_once_with",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_ويث": "kgb.agency.SpyAgency.assertSpyCalledWith",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_كاليد_ويث_2": "kgb.agency.SpyAgency.assert_spy_called_with",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_نوت_كاليد": "kgb.agency.SpyAgency.assertSpyNotCalled",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_نوت_كاليد_2": "kgb.agency.SpyAgency.assert_spy_not_called",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_نوت_كاليد_ويث": "kgb.agency.SpyAgency.assertSpyNotCalledWith",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_سبي_نوت_كاليد_ويث_2": "kgb.agency.SpyAgency.assert_spy_not_called_with",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_يملك_سبي": "kgb.agency.SpyAgency.assertHasSpy",
    "كجب_اجينسي_سبي_اجينسي_اسيرت_يملك_سبي_2": "kgb.agency.SpyAgency.assert_has_spy",
    "كجب_اجينسي_سبي_اجينسي_تير_دون": "kgb.agency.SpyAgency.tearDown",
    "كجب_اجينسي_سبي_اجينسي_جلب_سبي": "kgb.agency.SpyAgency.get_spy",
    "كجب_اجينسي_سبي_اجينسي_سبي_عند": "kgb.agency.SpyAgency.spy_on",
    "كجب_اجينسي_سبي_اجينسي_سبي_فور": "kgb.agency.SpyAgency.spy_for",
    "كجب_اجينسي_سبي_اجينسي_ونسبي": "kgb.agency.SpyAgency.unspy",
    "كجب_اجينسي_سبي_اجينسي_ونسبي_كل": "kgb.agency.SpyAgency.unspy_all",
    "كجب_بيكومبات_يتيركيس": "kgb.pycompat.iterkeys",
    "كجب_بيكومبات_يتيريتيمس": "kgb.pycompat.iteritems",
    "كجب_جلب_باكاج_فيرسيون": "kgb.get_package_version",
    "كجب_جلب_فيرسيون_نص": "kgb.get_version_string",
    "كجب_سبيس_فونكتيون_سبي": "kgb.spies.FunctionSpy",
    "كجب_سبيس_فونكتيون_سبي_آخر_ريتورنيد": "kgb.spies.FunctionSpy.last_returned",
    "كجب_سبيس_فونكتيون_سبي_آخر_ريسيد": "kgb.spies.FunctionSpy.last_raised",
    "كجب_سبيس_فونكتيون_سبي_آخر_ريسيد_ويث_ميساج": "kgb.spies.FunctionSpy.last_raised_with_message",
    "كجب_سبيس_فونكتيون_سبي_آخر_كاليد_ويث": "kgb.spies.FunctionSpy.last_called_with",
    "كجب_سبيس_فونكتيون_سبي_استدعاء_وريجينال": "kgb.spies.FunctionSpy.call_original",
    "كجب_سبيس_فونكتيون_سبي_ريتورنيد": "kgb.spies.FunctionSpy.returned",
    "كجب_سبيس_فونكتيون_سبي_ريسيت_كالس": "kgb.spies.FunctionSpy.reset_calls",
    "كجب_سبيس_فونكتيون_سبي_ريسيد": "kgb.spies.FunctionSpy.raised",
    "كجب_سبيس_فونكتيون_سبي_ريسيد_ويث_ميساج": "kgb.spies.FunctionSpy.raised_with_message",
    "كجب_سبيس_فونكتيون_سبي_كاليد_ويث": "kgb.spies.FunctionSpy.called_with",
    "كجب_سبيس_فونكتيون_سبي_ونسبي": "kgb.spies.FunctionSpy.unspy",
    "كجب_سيجناتور_أساس_فونكتيون_سيج": "kgb.signature.BaseFunctionSig",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_فورمات_ارج_سبيك": "kgb.signature.BaseFunctionSig.format_arg_spec",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_فورمات_فوروارد_استدعاء_ارج": "kgb.signature.BaseFunctionSig.format_forward_call_arg",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_فورمات_فوروارد_استدعاء_ارجس": "kgb.signature.BaseFunctionSig.format_forward_call_args",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_فيناليز_حالة": "kgb.signature.BaseFunctionSig.finalize_state",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_هل_كومباتيبل_ويث": "kgb.signature.BaseFunctionSig.is_compatible_with",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2": "kgb.signature.FunctionSigPy2",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_فورمات_ارج_سبيك": "kgb.signature.FunctionSigPy2.format_arg_spec",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_فورمات_فوروارد_استدعاء_ارج": "kgb.signature.FunctionSigPy2.format_forward_call_arg",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3": "kgb.signature.FunctionSigPy3",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_فورمات_ارج_سبيك": "kgb.signature.FunctionSigPy3.format_arg_spec",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_فورمات_فوروارد_استدعاء_ارج": "kgb.signature.FunctionSigPy3.format_forward_call_arg",
    "كجب_كالس_سبي_استدعاء": "kgb.calls.SpyCall",
    "كجب_كالس_سبي_استدعاء_ريتورنيد": "kgb.calls.SpyCall.returned",
    "كجب_كالس_سبي_استدعاء_ريسيد": "kgb.calls.SpyCall.raised",
    "كجب_كالس_سبي_استدعاء_ريسيد_ويث_ميساج": "kgb.calls.SpyCall.raised_with_message",
    "كجب_كالس_سبي_استدعاء_كاليد_ويث": "kgb.calls.SpyCall.called_with",
    "كجب_كونتيكستماناجيرس_سبي_عند": "kgb.contextmanagers.spy_on",
    "كجب_هل_ريليس": "kgb.is_release",
    "كجب_وبس_أساس_سبي_وبيراتيون": "kgb.ops.BaseSpyOperation",
    "كجب_وبس_أساس_سبي_وبيراتيون_سيتوب": "kgb.ops.BaseSpyOperation.setup",
    "كجب_وبس_أساس_سبي_وبيراتيون_هاندل_استدعاء": "kgb.ops.BaseSpyOperation.handle_call",
    "كجب_وبس_أساس_ماتشينج_سبي_وبيراتيون": "kgb.ops.BaseMatchingSpyOperation",
    "كجب_وبس_أساس_ماتشينج_سبي_وبيراتيون_جلب_استدعاء_طابق_إعداد": "kgb.ops.BaseMatchingSpyOperation.get_call_match_config",
    "كجب_وبس_أساس_ماتشينج_سبي_وبيراتيون_سيتوب": "kgb.ops.BaseMatchingSpyOperation.setup",
    "كجب_وبس_أساس_ماتشينج_سبي_وبيراتيون_فاليدات_استدعاء": "kgb.ops.BaseMatchingSpyOperation.validate_call",
    "كجب_وبس_أساس_ماتشينج_سبي_وبيراتيون_هاندل_استدعاء": "kgb.ops.BaseMatchingSpyOperation.handle_call",
    "كجب_وبس_سبي_وب_ريتورن": "kgb.ops.SpyOpReturn",
    "كجب_وبس_سبي_وب_ريتورن_هاندل_استدعاء": "kgb.ops.SpyOpReturn.handle_call",
    "كجب_وبس_سبي_وب_ريتورن_ين_وردير": "kgb.ops.SpyOpReturnInOrder",
    "كجب_وبس_سبي_وب_ريس": "kgb.ops.SpyOpRaise",
    "كجب_وبس_سبي_وب_ريس_هاندل_استدعاء": "kgb.ops.SpyOpRaise.handle_call",
    "كجب_وبس_سبي_وب_ريس_ين_وردير": "kgb.ops.SpyOpRaiseInOrder",
    "كجب_وبس_سبي_وب_طابق_أي": "kgb.ops.SpyOpMatchAny",
    "كجب_وبس_سبي_وب_طابق_أي_جلب_استدعاء_طابق_إعداد": "kgb.ops.SpyOpMatchAny.get_call_match_config",
    "كجب_وبس_سبي_وب_طابق_ين_وردير": "kgb.ops.SpyOpMatchInOrder",
    "كجب_وبس_سبي_وب_طابق_ين_وردير_جلب_استدعاء_طابق_إعداد": "kgb.ops.SpyOpMatchInOrder.get_call_match_config",
    "كجب_وتيلس_جلب_ديفينيد_اتر_قيمة": "kgb.utils.get_defined_attr_value",
    "كجب_وتيلس_فورمات_سبي_كوارجس": "kgb.utils.format_spy_kwargs",
    "كجب_وتيلس_هل_اتر_ديفينيد_عند_انسيستور": "kgb.utils.is_attr_defined_on_ancestor",
    "كجب_يرورس_ونيكسبيكتيد_استدعاء_خطأ": "kgb.errors.UnexpectedCallError",
    "كجب_يرورس_يكسيستينج_سبي_خطأ": "kgb.errors.ExistingSpyError",
    "كجب_يرورس_ينتيرنال_KGB_خطأ": "kgb.errors.InternalKGBError",
    "كجب_يرورس_ينكومباتيبل_فونكتيون_خطأ": "kgb.errors.IncompatibleFunctionError",
}

KGB_CONSTS = {
    "كجب_سبيس_فونكتيون_سبي_TYPE_BOUND_ميثود": "kgb.spies.FunctionSpy.TYPE_BOUND_METHOD",
    "كجب_سبيس_فونكتيون_سبي_TYPE_فونكتيون": "kgb.spies.FunctionSpy.TYPE_FUNCTION",
    "كجب_سبيس_فونكتيون_سبي_TYPE_ونباوند_ميثود": "kgb.spies.FunctionSpy.TYPE_UNBOUND_METHOD",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_TYPE_BOUND_ميثود": "kgb.signature.BaseFunctionSig.TYPE_BOUND_METHOD",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_TYPE_فونكتيون": "kgb.signature.BaseFunctionSig.TYPE_FUNCTION",
    "كجب_سيجناتور_أساس_فونكتيون_سيج_TYPE_ونباوند_ميثود": "kgb.signature.BaseFunctionSig.TYPE_UNBOUND_METHOD",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_FUNC_CODE_ATTR": "kgb.signature.FunctionSigPy2.FUNC_CODE_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_FUNC_NAME_ATTR": "kgb.signature.FunctionSigPy2.FUNC_NAME_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_FUNC_جلوبالس_ATTR": "kgb.signature.FunctionSigPy2.FUNC_GLOBALS_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_FUNC_ديفاولتس_ATTR": "kgb.signature.FunctionSigPy2.FUNC_DEFAULTS_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_FUNC_كلوسور_ATTR": "kgb.signature.FunctionSigPy2.FUNC_CLOSURE_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_2_ميثود_SELF_ATTR": "kgb.signature.FunctionSigPy2.METHOD_SELF_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_FUNC_CODE_ATTR": "kgb.signature.FunctionSigPy3.FUNC_CODE_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_FUNC_NAME_ATTR": "kgb.signature.FunctionSigPy3.FUNC_NAME_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_FUNC_جلوبالس_ATTR": "kgb.signature.FunctionSigPy3.FUNC_GLOBALS_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_FUNC_ديفاولتس_ATTR": "kgb.signature.FunctionSigPy3.FUNC_DEFAULTS_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_FUNC_كلوسور_ATTR": "kgb.signature.FunctionSigPy3.FUNC_CLOSURE_ATTR",
    "كجب_سيجناتور_فونكتيون_سيج_بي_3_ميثود_SELF_ATTR": "kgb.signature.FunctionSigPy3.METHOD_SELF_ATTR",
}

IMPORT_MODULES = ['kgb', 'kgb.agency', 'kgb.calls', 'kgb.contextmanagers', 'kgb.errors', 'kgb.ops', 'kgb.pycompat', 'kgb.signature', 'kgb.spies', 'kgb.utils']
IMPORT_CHECK = r"(?<![\w.])(?:kgb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KGB_HELP = [
    "# kgb - مكتبة kgb للغة APL",
]

_KGB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kgb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KGB_CONSTS:
        return KGB_CONSTS[word]
    if word in KGB_FUNCS:
        return KGB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KGB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KGB_TOKEN.sub(_kgb_replace, text)
