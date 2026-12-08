"""مولّد تلقائياً — مكتبة replm لـ APL.

مكتبة replm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية replm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPLM_FUNCS = {
    "ريبلم_أنواع_RLM_ريسبونس": "replm.types.RLMResponse",
    "ريبلم_أنواع_RLM_يفينت": "replm.types.RLMEvent",
    "ريبلم_أنواع_هيستوري_ينتري": "replm.types.HistoryEntry",
    "ريبلم_إعداد_RLM_إعداد": "replm.config.RLMConfig",
    "ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير": "replm.async_sub_caller.AsyncSubCallManager",
    "ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ضبط_كورينت_يتيراتيون": "replm.async_sub_caller.AsyncSubCallManager.set_current_iteration",
    "ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ضبط_لوب": "replm.async_sub_caller.AsyncSubCallManager.set_loop",
    "ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ضبط_يفينت_رد_نداء": "replm.async_sub_caller.AsyncSubCallManager.set_event_callback",
    "ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ماك_باتش_فن": "replm.async_sub_caller.AsyncSubCallManager.make_batch_fn",
    "ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ماك_كويري_فن": "replm.async_sub_caller.AsyncSubCallManager.make_query_fn",
    "ريبلم_اسينك_ورتشيستراتور_اسينك_ورتشيستراتور": "replm.async_orchestrator.AsyncOrchestrator",
    "ريبلم_اسينك_ورتشيستراتور_اسينك_ورتشيستراتور_شغّل": "replm.async_orchestrator.AsyncOrchestrator.run",
    "ريبلم_بارسير_بارس_ريسبونس": "replm.parser.parse_response",
    "ريبلم_بارسير_بارسيد_ريسبونس": "replm.parser.ParsedResponse",
    "ريبلم_برومبت_بويلد_روت_سيستيم_برومبت": "replm.prompt.build_root_system_prompt",
    "ريبلم_برومبت_بويلد_نودج_برومبت": "replm.prompt.build_nudge_prompt",
    "ريبلم_بودجيت_شاريد_بودجيت": "replm.budget.SharedBudget",
    "ريبلم_بودجيت_شاريد_بودجيت_أضف_توكينس": "replm.budget.SharedBudget.add_tokens",
    "ريبلم_بودجيت_شاريد_بودجيت_ينكريمينت_استدعاء": "replm.budget.SharedBudget.increment_call",
    "ريبلم_تدفق_تدفق_مقطع": "replm.stream.StreamChunk",
    "ريبلم_تدفق_تدفق_ورتشيستراتور": "replm.stream.StreamOrchestrator",
    "ريبلم_تدفق_تدفق_ورتشيستراتور_شغّل": "replm.stream.StreamOrchestrator.run",
    "ريبلم_تراسينج_سبان": "replm.tracing.span",
    "ريبلم_ذاكرة_مؤقتة_ذاكرة_مؤقتة_إحصاءات": "replm.cache.CacheStats",
    "ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة": "replm.cache.SubCallCache",
    "ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة_بوت": "replm.cache.SubCallCache.put",
    "ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة_جلب": "replm.cache.SubCallCache.get",
    "ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة_مفتاح": "replm.cache.SubCallCache.key",
    "ريبلم_ريبل_REPL_ينفيرونمينت": "replm.repl.REPLEnvironment",
    "ريبلم_ريبل_REPL_ينفيرونمينت_جلب_فاريابل": "replm.repl.REPLEnvironment.get_variable",
    "ريبلم_ريبل_REPL_ينفيرونمينت_يكسيكوت": "replm.repl.REPLEnvironment.execute",
    "ريبلم_ريبل_REPL_ينفيرونمينت_يملك_فاريابل": "replm.repl.REPLEnvironment.has_variable",
    "ريبلم_ساندبوكس_ريستريكتيد_بويلد_ساف_بويلتينس": "replm.sandbox.restricted.build_safe_builtins",
    "ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور": "replm.sandbox.subprocess_executor.SubprocessExecutor",
    "ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_إيقاف": "replm.sandbox.subprocess_executor.SubprocessExecutor.stop",
    "ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_بدء": "replm.sandbox.subprocess_executor.SubprocessExecutor.start",
    "ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_هل_اليف": "replm.sandbox.subprocess_executor.SubprocessExecutor.is_alive",
    "ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_يكسيكوت": "replm.sandbox.subprocess_executor.SubprocessExecutor.execute",
    "ريبلم_سوب_كالير_سوب_استدعاء_ماناجير": "replm.sub_caller.SubCallManager",
    "ريبلم_سوب_كالير_سوب_استدعاء_ماناجير_ضبط_كورينت_يتيراتيون": "replm.sub_caller.SubCallManager.set_current_iteration",
    "ريبلم_سوب_كالير_سوب_استدعاء_ماناجير_ضبط_يفينت_رد_نداء": "replm.sub_caller.SubCallManager.set_event_callback",
    "ريبلم_سوب_كالير_سوب_استدعاء_ماناجير_ماك_كويري_فن": "replm.sub_caller.SubCallManager.make_query_fn",
    "ريبلم_غلاف_RLM_غلاف": "replm.wrapper.RLMWrapper",
    "ريبلم_غلاف_RLM_غلاف_اجينيرات": "replm.wrapper.RLMWrapper.agenerate",
    "ريبلم_غلاف_RLM_غلاف_استريم_جينيرات": "replm.wrapper.RLMWrapper.astream_generate",
    "ريبلم_غلاف_RLM_غلاف_جينيرات": "replm.wrapper.RLMWrapper.generate",
    "ريبلم_كلينت_LLM_كلينت": "replm.client.LLMClient",
    "ريبلم_كلينت_LLM_كلينت_اكومبليت": "replm.client.LLMClient.acomplete",
    "ريبلم_كلينت_LLM_كلينت_كومبليت": "replm.client.LLMClient.complete",
    "ريبلم_كلينت_افتح_AI_ادابتير": "replm.client.OpenAIAdapter",
    "ريبلم_كلينت_افتح_AI_ادابتير_استريم": "replm.client.OpenAIAdapter.astream",
    "ريبلم_كلينت_افتح_AI_ادابتير_اكومبليت": "replm.client.OpenAIAdapter.acomplete",
    "ريبلم_كلينت_افتح_AI_ادابتير_كومبليت": "replm.client.OpenAIAdapter.complete",
    "ريبلم_كلينت_كومبليتيون_نتيجة": "replm.client.CompletionResult",
    "ريبلم_كلينت_كونتينت_تدفق": "replm.client.ContentStream",
    "ريبلم_كلينت_وراب_يف_نيديد": "replm.client.wrap_if_needed",
    "ريبلم_ميتاداتا_كونتيكست_إجمالي_طول": "replm.metadata.context_total_length",
    "ريبلم_ميتاداتا_كونتيكست_مقطع_لينجثس": "replm.metadata.context_chunk_lengths",
    "ريبلم_ميتاداتا_كونتيكست_نوع_لابيل": "replm.metadata.context_type_label",
    "ريبلم_ميتاداتا_ماك_ميتاداتا": "replm.metadata.make_metadata",
    "ريبلم_ورتشيستراتور_ورتشيستراتور": "replm.orchestrator.Orchestrator",
    "ريبلم_ورتشيستراتور_ورتشيستراتور_شغّل": "replm.orchestrator.Orchestrator.run",
    "ريبلم_يكسيبتيونس_REPL_يكسيكوتيون_خطأ": "replm.exceptions.REPLExecutionError",
    "ريبلم_يكسيبتيونس_RLM_خطأ": "replm.exceptions.RLMError",
    "ريبلم_يكسيبتيونس_أقصى_سوب_كالس_يكسيديد": "replm.exceptions.MaxSubCallsExceeded",
    "ريبلم_يكسيبتيونس_أقصى_يتيراتيونس_يكسيديد": "replm.exceptions.MaxIterationsExceeded",
    "ريبلم_يكسيبتيونس_ساندبوكس_مهلة": "replm.exceptions.SandboxTimeout",
}

REPLM_CONSTS = {
}

IMPORT_MODULES = ['replm', 'replm.async_orchestrator', 'replm.async_sub_caller', 'replm.budget', 'replm.cache', 'replm.client', 'replm.config', 'replm.exceptions', 'replm.metadata', 'replm.orchestrator', 'replm.parser', 'replm.prompt', 'replm.repl', 'replm.sandbox.restricted', 'replm.sandbox.subprocess_executor', 'replm.stream', 'replm.sub_caller', 'replm.tracing', 'replm.types', 'replm.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:replm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPLM_HELP = [
    "# replm - مكتبة replm للغة APL",
]

_REPLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _replm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPLM_CONSTS:
        return REPLM_CONSTS[word]
    if word in REPLM_FUNCS:
        return REPLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPLM_TOKEN.sub(_replm_replace, text)
