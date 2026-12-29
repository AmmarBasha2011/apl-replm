Last updated: 2026-12-08

# مكتبة replm للغة APL

مكتبة replm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `replm`.

## التثبيت

```
عمار مكتبة تحميل replm
```

أو من داخل مشروعك:

```apl
استورد replm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `replm`، فلازم تكون متسطبة:

```
pip install replm
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريبلم_أنواع_RLM_ريسبونس` | `replm.types.RLMResponse` | دالة |
| `ريبلم_أنواع_RLM_يفينت` | `replm.types.RLMEvent` | دالة |
| `ريبلم_أنواع_هيستوري_ينتري` | `replm.types.HistoryEntry` | دالة |
| `ريبلم_إعداد_RLM_إعداد` | `replm.config.RLMConfig` | دالة |
| `ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير` | `replm.async_sub_caller.AsyncSubCallManager` | دالة |
| `ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ضبط_كورينت_يتيراتيون` | `replm.async_sub_caller.AsyncSubCallManager.set_current_iteration` | دالة |
| `ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ضبط_لوب` | `replm.async_sub_caller.AsyncSubCallManager.set_loop` | دالة |
| `ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ضبط_يفينت_رد_نداء` | `replm.async_sub_caller.AsyncSubCallManager.set_event_callback` | دالة |
| `ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ماك_باتش_فن` | `replm.async_sub_caller.AsyncSubCallManager.make_batch_fn` | دالة |
| `ريبلم_اسينك_سوب_كالير_اسينك_سوب_استدعاء_ماناجير_ماك_كويري_فن` | `replm.async_sub_caller.AsyncSubCallManager.make_query_fn` | دالة |
| `ريبلم_اسينك_ورتشيستراتور_اسينك_ورتشيستراتور` | `replm.async_orchestrator.AsyncOrchestrator` | دالة |
| `ريبلم_اسينك_ورتشيستراتور_اسينك_ورتشيستراتور_شغّل` | `replm.async_orchestrator.AsyncOrchestrator.run` | دالة |
| `ريبلم_بارسير_بارس_ريسبونس` | `replm.parser.parse_response` | دالة |
| `ريبلم_بارسير_بارسيد_ريسبونس` | `replm.parser.ParsedResponse` | دالة |
| `ريبلم_برومبت_بويلد_روت_سيستيم_برومبت` | `replm.prompt.build_root_system_prompt` | دالة |
| `ريبلم_برومبت_بويلد_نودج_برومبت` | `replm.prompt.build_nudge_prompt` | دالة |
| `ريبلم_بودجيت_شاريد_بودجيت` | `replm.budget.SharedBudget` | دالة |
| `ريبلم_بودجيت_شاريد_بودجيت_أضف_توكينس` | `replm.budget.SharedBudget.add_tokens` | دالة |
| `ريبلم_بودجيت_شاريد_بودجيت_ينكريمينت_استدعاء` | `replm.budget.SharedBudget.increment_call` | دالة |
| `ريبلم_تدفق_تدفق_مقطع` | `replm.stream.StreamChunk` | دالة |
| `ريبلم_تدفق_تدفق_ورتشيستراتور` | `replm.stream.StreamOrchestrator` | دالة |
| `ريبلم_تدفق_تدفق_ورتشيستراتور_شغّل` | `replm.stream.StreamOrchestrator.run` | دالة |
| `ريبلم_تراسينج_سبان` | `replm.tracing.span` | دالة |
| `ريبلم_ذاكرة_مؤقتة_ذاكرة_مؤقتة_إحصاءات` | `replm.cache.CacheStats` | دالة |
| `ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة` | `replm.cache.SubCallCache` | دالة |
| `ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة_بوت` | `replm.cache.SubCallCache.put` | دالة |
| `ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة_جلب` | `replm.cache.SubCallCache.get` | دالة |
| `ريبلم_ذاكرة_مؤقتة_سوب_استدعاء_ذاكرة_مؤقتة_مفتاح` | `replm.cache.SubCallCache.key` | دالة |
| `ريبلم_ريبل_REPL_ينفيرونمينت` | `replm.repl.REPLEnvironment` | دالة |
| `ريبلم_ريبل_REPL_ينفيرونمينت_جلب_فاريابل` | `replm.repl.REPLEnvironment.get_variable` | دالة |
| `ريبلم_ريبل_REPL_ينفيرونمينت_يكسيكوت` | `replm.repl.REPLEnvironment.execute` | دالة |
| `ريبلم_ريبل_REPL_ينفيرونمينت_يملك_فاريابل` | `replm.repl.REPLEnvironment.has_variable` | دالة |
| `ريبلم_ساندبوكس_ريستريكتيد_بويلد_ساف_بويلتينس` | `replm.sandbox.restricted.build_safe_builtins` | دالة |
| `ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور` | `replm.sandbox.subprocess_executor.SubprocessExecutor` | دالة |
| `ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_إيقاف` | `replm.sandbox.subprocess_executor.SubprocessExecutor.stop` | دالة |
| `ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_بدء` | `replm.sandbox.subprocess_executor.SubprocessExecutor.start` | دالة |
| `ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_هل_اليف` | `replm.sandbox.subprocess_executor.SubprocessExecutor.is_alive` | دالة |
| `ريبلم_ساندبوكس_سوبروسيس_يكسيكوتور_سوبروسيس_يكسيكوتور_يكسيكوت` | `replm.sandbox.subprocess_executor.SubprocessExecutor.execute` | دالة |
| `ريبلم_سوب_كالير_سوب_استدعاء_ماناجير` | `replm.sub_caller.SubCallManager` | دالة |
| `ريبلم_سوب_كالير_سوب_استدعاء_ماناجير_ضبط_كورينت_يتيراتيون` | `replm.sub_caller.SubCallManager.set_current_iteration` | دالة |
| `ريبلم_سوب_كالير_سوب_استدعاء_ماناجير_ضبط_يفينت_رد_نداء` | `replm.sub_caller.SubCallManager.set_event_callback` | دالة |
| `ريبلم_سوب_كالير_سوب_استدعاء_ماناجير_ماك_كويري_فن` | `replm.sub_caller.SubCallManager.make_query_fn` | دالة |
| `ريبلم_غلاف_RLM_غلاف` | `replm.wrapper.RLMWrapper` | دالة |
| `ريبلم_غلاف_RLM_غلاف_اجينيرات` | `replm.wrapper.RLMWrapper.agenerate` | دالة |
| `ريبلم_غلاف_RLM_غلاف_استريم_جينيرات` | `replm.wrapper.RLMWrapper.astream_generate` | دالة |
| `ريبلم_غلاف_RLM_غلاف_جينيرات` | `replm.wrapper.RLMWrapper.generate` | دالة |
| `ريبلم_كلينت_LLM_كلينت` | `replm.client.LLMClient` | دالة |
| `ريبلم_كلينت_LLM_كلينت_اكومبليت` | `replm.client.LLMClient.acomplete` | دالة |
| `ريبلم_كلينت_LLM_كلينت_كومبليت` | `replm.client.LLMClient.complete` | دالة |
| `ريبلم_كلينت_افتح_AI_ادابتير` | `replm.client.OpenAIAdapter` | دالة |
| `ريبلم_كلينت_افتح_AI_ادابتير_استريم` | `replm.client.OpenAIAdapter.astream` | دالة |
| `ريبلم_كلينت_افتح_AI_ادابتير_اكومبليت` | `replm.client.OpenAIAdapter.acomplete` | دالة |
| `ريبلم_كلينت_افتح_AI_ادابتير_كومبليت` | `replm.client.OpenAIAdapter.complete` | دالة |
| `ريبلم_كلينت_كومبليتيون_نتيجة` | `replm.client.CompletionResult` | دالة |
| `ريبلم_كلينت_كونتينت_تدفق` | `replm.client.ContentStream` | دالة |
| `ريبلم_كلينت_وراب_يف_نيديد` | `replm.client.wrap_if_needed` | دالة |
| `ريبلم_ميتاداتا_كونتيكست_إجمالي_طول` | `replm.metadata.context_total_length` | دالة |
| `ريبلم_ميتاداتا_كونتيكست_مقطع_لينجثس` | `replm.metadata.context_chunk_lengths` | دالة |
| `ريبلم_ميتاداتا_كونتيكست_نوع_لابيل` | `replm.metadata.context_type_label` | دالة |
| `ريبلم_ميتاداتا_ماك_ميتاداتا` | `replm.metadata.make_metadata` | دالة |
| `ريبلم_ورتشيستراتور_ورتشيستراتور` | `replm.orchestrator.Orchestrator` | دالة |
| `ريبلم_ورتشيستراتور_ورتشيستراتور_شغّل` | `replm.orchestrator.Orchestrator.run` | دالة |
| `ريبلم_يكسيبتيونس_REPL_يكسيكوتيون_خطأ` | `replm.exceptions.REPLExecutionError` | دالة |
| `ريبلم_يكسيبتيونس_RLM_خطأ` | `replm.exceptions.RLMError` | دالة |
| `ريبلم_يكسيبتيونس_أقصى_سوب_كالس_يكسيديد` | `replm.exceptions.MaxSubCallsExceeded` | دالة |
| `ريبلم_يكسيبتيونس_أقصى_يتيراتيونس_يكسيديد` | `replm.exceptions.MaxIterationsExceeded` | دالة |
| `ريبلم_يكسيبتيونس_ساندبوكس_مهلة` | `replm.exceptions.SandboxTimeout` | دالة |
