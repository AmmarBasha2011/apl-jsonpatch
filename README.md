Last updated: 2026-12-01

# مكتبة jsonpatch للغة APL

ترقيع JSON. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonpatch`.

## التثبيت

```
عمار مكتبة تحميل jsonpatch
```

أو من داخل مشروعك:

```apl
استورد jsonpatch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonpatch`، فلازم تكون متسطبة:

```
pip install jsonpatch
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيسون_باتش_أضف_وبيراتيون` | `jsonpatch.AddOperation` | دالة |
| `جيسون_باتش_ألحق_وبيراتيون` | `jsonpatch.AppendOperation` | دالة |
| `جيسون_باتش_ابلي_باتش` | `jsonpatch.apply_patch` | دالة |
| `جيسون_باتش_احذف_وبيراتيون` | `jsonpatch.RemoveOperation` | دالة |
| `جيسون_باتش_انسخ_وبيراتيون` | `jsonpatch.CopyOperation` | دالة |
| `جيسون_باتش_باتش_وبيراتيون` | `jsonpatch.PatchOperation` | دالة |
| `جيسون_باتش_باتش_وبيراتيون_ابلي` | `jsonpatch.PatchOperation.apply` | دالة |
| `جيسون_باتش_باتش_وبيراتيون_جلب_جزء` | `jsonpatch.PatchOperation.get_part` | دالة |
| `جيسون_باتش_باتش_وبيراتيون_ضبط_جزء` | `jsonpatch.PatchOperation.set_part` | دالة |
| `جيسون_باتش_تيست_وبيراتيون` | `jsonpatch.TestOperation` | دالة |
| `جيسون_باتش_جسون_باتش` | `jsonpatch.JsonPatch` | دالة |
| `جيسون_باتش_جسون_باتش_إلى_نص` | `jsonpatch.JsonPatch.to_string` | دالة |
| `جيسون_باتش_جسون_باتش_ابلي` | `jsonpatch.JsonPatch.apply` | دالة |
| `جيسون_باتش_جسون_باتش_استثناء` | `jsonpatch.JsonPatchException` | دالة |
| `جيسون_باتش_جسون_باتش_تيست_فيليد` | `jsonpatch.JsonPatchTestFailed` | دالة |
| `جيسون_باتش_جسون_باتش_جسون_دومبير` | `jsonpatch.JsonPatch.json_dumper` | دالة |
| `جيسون_باتش_جسون_باتش_جسون_لودير` | `jsonpatch.JsonPatch.json_loader` | دالة |
| `جيسون_باتش_جسون_باتش_فروم_ديف` | `jsonpatch.JsonPatch.from_diff` | دالة |
| `جيسون_باتش_جسون_باتش_فروم_نص` | `jsonpatch.JsonPatch.from_string` | دالة |
| `جيسون_باتش_جسون_باتش_كونفليكت` | `jsonpatch.JsonPatchConflict` | دالة |
| `جيسون_باتش_جسون_باتش_مسار_نوت_فاوند` | `jsonpatch.JsonPatchPathNotFound` | دالة |
| `جيسون_باتش_جسون_باتش_ويث_ألحق` | `jsonpatch.JsonPatchWithAppend` | دالة |
| `جيسون_باتش_جسون_باتش_ويث_ألحق_فروم_ديف` | `jsonpatch.JsonPatchWithAppend.from_diff` | دالة |
| `جيسون_باتش_ديف_بويلدير` | `jsonpatch.DiffBuilder` | دالة |
| `جيسون_باتش_ديف_بويلدير_أدرج` | `jsonpatch.DiffBuilder.insert` | دالة |
| `جيسون_باتش_ديف_بويلدير_احذف` | `jsonpatch.DiffBuilder.remove` | دالة |
| `جيسون_باتش_ديف_بويلدير_خذ_فهرس` | `jsonpatch.DiffBuilder.take_index` | دالة |
| `جيسون_باتش_ديف_بويلدير_ستور_فهرس` | `jsonpatch.DiffBuilder.store_index` | دالة |
| `جيسون_باتش_ديف_بويلدير_يكسيكوت` | `jsonpatch.DiffBuilder.execute` | دالة |
| `جيسون_باتش_ريبلاك_وبيراتيون` | `jsonpatch.ReplaceOperation` | دالة |
| `جيسون_باتش_ماك_باتش` | `jsonpatch.make_patch` | دالة |
| `جيسون_باتش_مسار_اربط` | `jsonpatch.path_join` | دالة |
| `جيسون_باتش_مسار_قسّم` | `jsonpatch.path_split` | دالة |
| `جيسون_باتش_موف_وبيراتيون` | `jsonpatch.MoveOperation` | دالة |
| `جيسون_باتش_موف_وبيراتيون_جلب_فروم_جزء` | `jsonpatch.MoveOperation.get_from_part` | دالة |
| `جيسون_باتش_موف_وبيراتيون_ضبط_فروم_جزء` | `jsonpatch.MoveOperation.set_from_part` | دالة |
| `جيسون_باتش_مولتيديكت` | `jsonpatch.multidict` | دالة |
| `جيسون_باتش_ينفاليد_جسون_باتش` | `jsonpatch.InvalidJsonPatch` | دالة |
