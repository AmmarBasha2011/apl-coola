# مكتبة coola للغة APL

مكتبة coola للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `coola`.

## التثبيت

```
عمار مكتبة تحميل coola
```

أو من داخل مشروعك:

```apl
استورد coola
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `coola`، فلازم تكون متسطبة:

```
pip install coola
```

## الكلمات اللي بتضيفها

**159 عنصراً عربياً** (الدوال: 123، الثوابت: 36).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كولا_ديسبلي_بيدانتيك_ريبر_بيدانتيك_موديل` | `coola.display.pydantic.repr_pydantic_model` | دالة |
| `كولا_ديسبلي_بيدانتيك_سيكريت_فيلد_ناميس` | `coola.display.pydantic.secret_field_names` | دالة |
| `كولا_ديسبلي_بيدانتيك_نص_بيدانتيك_موديل` | `coola.display.pydantic.str_pydantic_model` | دالة |
| `كولا_ديسبلي_كولورلوج_كونفيجور_كولورلوج_تسجيل` | `coola.display.colorlog.configure_colorlog_logging` | دالة |
| `كولا_ديسبلي_ميكسين_أساس_ديسبلي_ميكسين` | `coola.display.mixin.BaseDisplayMixin` | دالة |
| `كولا_ديسبلي_ميكسين_مولتيلين_ديسبلي_ميكسين` | `coola.display.mixin.MultilineDisplayMixin` | دالة |
| `كولا_ديسبلي_ميكسين_ينلين_ديسبلي_ميكسين` | `coola.display.mixin.InlineDisplayMixin` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير` | `coola.reducer.base.BaseBasicReducer` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_أدنى` | `coola.reducer.base.BaseBasicReducer.min` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_أقصى` | `coola.reducer.base.BaseBasicReducer.max` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_ستد` | `coola.reducer.base.BaseBasicReducer.std` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_كوانتيل` | `coola.reducer.base.BaseBasicReducer.quantile` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_متوسط` | `coola.reducer.base.BaseBasicReducer.mean` | دالة |
| `كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_وسيط` | `coola.reducer.base.BaseBasicReducer.median` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير` | `coola.reducer.base.BaseReducer` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_أدنى` | `coola.reducer.base.BaseReducer.min` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_أقصى` | `coola.reducer.base.BaseReducer.max` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_رتّب` | `coola.reducer.base.BaseReducer.sort` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_ستد` | `coola.reducer.base.BaseReducer.std` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_كوانتيل` | `coola.reducer.base.BaseReducer.quantile` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_متوسط` | `coola.reducer.base.BaseReducer.mean` | دالة |
| `كولا_ريدوسير_أساس_أساس_ريدوسير_وسيط` | `coola.reducer.base.BaseReducer.median` | دالة |
| `كولا_ريدوسير_أساس_يمبتي_تسلسل_خطأ` | `coola.reducer.base.EmptySequenceError` | دالة |
| `كولا_ريدوسير_تورتش_تورتش_ريدوسير` | `coola.reducer.torch.TorchReducer` | دالة |
| `كولا_ريدوسير_تورتش_تورتش_ريدوسير_رتّب` | `coola.reducer.torch.TorchReducer.sort` | دالة |
| `كولا_ريدوسير_ناتيف_ناتيف_ريدوسير` | `coola.reducer.native.NativeReducer` | دالة |
| `كولا_ريدوسير_ناتيف_ناتيف_ريدوسير_رتّب` | `coola.reducer.native.NativeReducer.sort` | دالة |
| `كولا_ريدوسير_نومبي_نومبي_ريدوسير` | `coola.reducer.numpy.NumpyReducer` | دالة |
| `كولا_ريدوسير_نومبي_نومبي_ريدوسير_رتّب` | `coola.reducer.numpy.NumpyReducer.sort` | دالة |
| `كولا_ريدوسير_وتيلس_اوتو_ريدوسير` | `coola.reducer.utils.auto_reducer` | دالة |
| `كولا_فاكتوري_ريسولف_ريسولف_وبجيكت` | `coola.factory.resolve.resolve_object` | دالة |
| `كولا_فاكتوري_ريسولف_فاكتوري` | `coola.factory.resolve.factory` | دالة |
| `كولا_فاكتوري_ينستانتياتيون_يمبورت_وبجيكت` | `coola.factory.instantiation.import_object` | دالة |
| `كولا_فاكتوري_ينستانتياتيون_ينستانتيات_وبجيكت` | `coola.factory.instantiation.instantiate_object` | دالة |
| `كولا_وتيلس_إحصاءات_كوانتيل` | `coola.utils.stats.quantile` | دالة |
| `كولا_وتيلس_اري_إلى_اري` | `coola.utils.array.to_array` | دالة |
| `كولا_وتيلس_باتشينج_باتشيفي` | `coola.utils.batching.batchify` | دالة |
| `كولا_وتيلس_باسورد_جلب_باسورد` | `coola.utils.password.get_password` | دالة |
| `كولا_وتيلس_بلوم_صفّي_بلوم_صفّي` | `coola.utils.bloom_filter.BloomFilter` | دالة |
| `كولا_وتيلس_بلوم_صفّي_بلوم_صفّي_أضف_اند_تشيك` | `coola.utils.bloom_filter.BloomFilter.add_and_check` | دالة |
| `كولا_وتيلس_تاريخ_إلى_تاريخ` | `coola.utils.date.to_date` | دالة |
| `كولا_وتيلس_تاريخ_إلى_تاريخ_ووقت` | `coola.utils.date.to_datetime` | دالة |
| `كولا_وتيلس_تاريخ_جلب_تودي_تاريخ` | `coola.utils.date.get_today_date` | دالة |
| `كولا_وتيلس_تيمينج_تيميبلوك` | `coola.utils.timing.timeblock` | دالة |
| `كولا_وتيلس_تيمينج_تيمينج_نتيجة` | `coola.utils.timing.TimingResult` | دالة |
| `كولا_وتيلس_تينسور_إلى_تينسور` | `coola.utils.tensor.to_tensor` | دالة |
| `كولا_وتيلس_سيكريت_ماسك_سيكريت` | `coola.utils.secret.mask_secret` | دالة |
| `كولا_وتيلس_فالباك_فاكتوري_ماك_فاك_فونكتيون` | `coola.utils.fallback.factory.make_fake_function` | دالة |
| `كولا_وتيلس_فالباك_فاكتوري_ماك_فاك_كلاس` | `coola.utils.fallback.factory.make_fake_class` | دالة |
| `كولا_وتيلس_فورمات_جد_بيست_بيت_ونيت` | `coola.utils.format.find_best_byte_unit` | دالة |
| `كولا_وتيلس_فورمات_ريبر_تسلسل` | `coola.utils.format.repr_sequence` | دالة |
| `كولا_وتيلس_فورمات_ريبر_تسلسل_سطر` | `coola.utils.format.repr_sequence_line` | دالة |
| `كولا_وتيلس_فورمات_ريبر_مابينج` | `coola.utils.format.repr_mapping` | دالة |
| `كولا_وتيلس_فورمات_ريبر_مابينج_سطر` | `coola.utils.format.repr_mapping_line` | دالة |
| `كولا_وتيلس_فورمات_ريبر_يندينت` | `coola.utils.format.repr_indent` | دالة |
| `كولا_وتيلس_فورمات_ماك_بار` | `coola.utils.format.make_bar` | دالة |
| `كولا_وتيلس_فورمات_نص_تسلسل` | `coola.utils.format.str_sequence` | دالة |
| `كولا_وتيلس_فورمات_نص_تسلسل_سطر` | `coola.utils.format.str_sequence_line` | دالة |
| `كولا_وتيلس_فورمات_نص_مابينج` | `coola.utils.format.str_mapping` | دالة |
| `كولا_وتيلس_فورمات_نص_مابينج_سطر` | `coola.utils.format.str_mapping_line` | دالة |
| `كولا_وتيلس_فورمات_نص_هومان_بيت_حجم` | `coola.utils.format.str_human_byte_size` | دالة |
| `كولا_وتيلس_فورمات_نص_وقت_هومان` | `coola.utils.format.str_time_human` | دالة |
| `كولا_وتيلس_فورمات_نص_يندينت` | `coola.utils.format.str_indent` | دالة |
| `كولا_وتيلس_فيرسيون_كومبار_فيرسيون` | `coola.utils.version.compare_version` | دالة |
| `كولا_وتيلس_كونفيرسيون_إلى_جسونابل` | `coola.utils.conversion.to_jsonable` | دالة |
| `كولا_وتيلس_مابينج_رتّب_حسب_قيم` | `coola.utils.mapping.sort_by_values` | دالة |
| `كولا_وتيلس_مابينج_رتّب_حسب_مفاتيح` | `coola.utils.mapping.sort_by_keys` | دالة |
| `كولا_وتيلس_مسار_جد_روت_باكاج_بارينت` | `coola.utils.path.find_root_package_parent` | دالة |
| `كولا_وتيلس_مسار_سانيتيز_مسار` | `coola.utils.path.sanitize_path` | دالة |
| `كولا_وتيلس_مسار_وركينج_ديريكتوري` | `coola.utils.path.working_directory` | دالة |
| `كولا_وتيلس_نص_احذف_يمبتي_أسطر` | `coola.utils.string.remove_empty_lines` | دالة |
| `كولا_وتيلس_نص_ترونكات_نص` | `coola.utils.string.truncate_str` | دالة |
| `كولا_وتيلس_نص_حرف_ديف_سوماري` | `coola.utils.string.char_diff_summary` | دالة |
| `كولا_وتيلس_نص_ديف_ونيفيد_ديف` | `coola.utils.text_diff.unified_diff` | دالة |
| `كولا_وتيلس_نص_سلوجيفي` | `coola.utils.string.slugify` | دالة |
| `كولا_وتيلس_نص_عدد_أسطر` | `coola.utils.string.count_lines` | دالة |
| `كولا_وتيلس_يمبورتس_باكاجينج_باكاجينج_افيلابل` | `coola.utils.imports.packaging.packaging_available` | دالة |
| `كولا_وتيلس_يمبورتس_باكاجينج_تشيك_باكاجينج` | `coola.utils.imports.packaging.check_packaging` | دالة |
| `كولا_وتيلس_يمبورتس_باكاجينج_ريس_باكاجينج_ميسينج_خطأ` | `coola.utils.imports.packaging.raise_packaging_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_بانداس_بانداس_افيلابل` | `coola.utils.imports.pandas.pandas_available` | دالة |
| `كولا_وتيلس_يمبورتس_بانداس_تشيك_بانداس` | `coola.utils.imports.pandas.check_pandas` | دالة |
| `كولا_وتيلس_يمبورتس_بانداس_ريس_بانداس_ميسينج_خطأ` | `coola.utils.imports.pandas.raise_pandas_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_بولارس_بولارس_افيلابل` | `coola.utils.imports.polars.polars_available` | دالة |
| `كولا_وتيلس_يمبورتس_بولارس_تشيك_بولارس` | `coola.utils.imports.polars.check_polars` | دالة |
| `كولا_وتيلس_يمبورتس_بولارس_ريس_بولارس_ميسينج_خطأ` | `coola.utils.imports.polars.raise_polars_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_بيارو_بيارو_افيلابل` | `coola.utils.imports.pyarrow.pyarrow_available` | دالة |
| `كولا_وتيلس_يمبورتس_بيارو_تشيك_بيارو` | `coola.utils.imports.pyarrow.check_pyarrow` | دالة |
| `كولا_وتيلس_يمبورتس_بيارو_ريس_بيارو_ميسينج_خطأ` | `coola.utils.imports.pyarrow.raise_pyarrow_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_بيدانتيك_بيدانتيك_افيلابل` | `coola.utils.imports.pydantic.pydantic_available` | دالة |
| `كولا_وتيلس_يمبورتس_بيدانتيك_تشيك_بيدانتيك` | `coola.utils.imports.pydantic.check_pydantic` | دالة |
| `كولا_وتيلس_يمبورتس_بيدانتيك_ريس_بيدانتيك_ميسينج_خطأ` | `coola.utils.imports.pydantic.raise_pydantic_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_تورتش_تشيك_تورتش` | `coola.utils.imports.torch.check_torch` | دالة |
| `كولا_وتيلس_يمبورتس_تورتش_تورتش_افيلابل` | `coola.utils.imports.torch.torch_available` | دالة |
| `كولا_وتيلس_يمبورتس_تورتش_ريس_تورتش_ميسينج_خطأ` | `coola.utils.imports.torch.raise_torch_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_تورتش_نومبي_تشيك_تورتش_نومبي` | `coola.utils.imports.torch_numpy.check_torch_numpy` | دالة |
| `كولا_وتيلس_يمبورتس_تورتش_نومبي_تورتش_نومبي_افيلابل` | `coola.utils.imports.torch_numpy.torch_numpy_available` | دالة |
| `كولا_وتيلس_يمبورتس_جاكس_تشيك_جاكس` | `coola.utils.imports.jax.check_jax` | دالة |
| `كولا_وتيلس_يمبورتس_جاكس_جاكس_افيلابل` | `coola.utils.imports.jax.jax_available` | دالة |
| `كولا_وتيلس_يمبورتس_جاكس_ريس_جاكس_ميسينج_خطأ` | `coola.utils.imports.jax.raise_jax_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_ريتش_تشيك_ريتش` | `coola.utils.imports.rich.check_rich` | دالة |
| `كولا_وتيلس_يمبورتس_ريتش_ريتش_افيلابل` | `coola.utils.imports.rich.rich_available` | دالة |
| `كولا_وتيلس_يمبورتس_ريتش_ريس_ريتش_ميسينج_خطأ` | `coola.utils.imports.rich.raise_rich_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_كساري_تشيك_كساري` | `coola.utils.imports.xarray.check_xarray` | دالة |
| `كولا_وتيلس_يمبورتس_كساري_ريس_كساري_ميسينج_خطأ` | `coola.utils.imports.xarray.raise_xarray_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_كساري_كساري_افيلابل` | `coola.utils.imports.xarray.xarray_available` | دالة |
| `كولا_وتيلس_يمبورتس_كسول_كسول_مودول` | `coola.utils.imports.lazy.LazyModule` | دالة |
| `كولا_وتيلس_يمبورتس_كسول_كسول_يمبورت` | `coola.utils.imports.lazy.lazy_import` | دالة |
| `كولا_وتيلس_يمبورتس_كولورلوج_تشيك_كولورلوج` | `coola.utils.imports.colorlog.check_colorlog` | دالة |
| `كولا_وتيلس_يمبورتس_كولورلوج_ريس_كولورلوج_ميسينج_خطأ` | `coola.utils.imports.colorlog.raise_colorlog_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_كولورلوج_كولورلوج_افيلابل` | `coola.utils.imports.colorlog.colorlog_available` | دالة |
| `كولا_وتيلس_يمبورتس_نومبي_تشيك_نومبي` | `coola.utils.imports.numpy.check_numpy` | دالة |
| `كولا_وتيلس_يمبورتس_نومبي_ريس_نومبي_ميسينج_خطأ` | `coola.utils.imports.numpy.raise_numpy_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_نومبي_نومبي_افيلابل` | `coola.utils.imports.numpy.numpy_available` | دالة |
| `كولا_وتيلس_يمبورتس_ونيفيرسال_تشيك_باكاج` | `coola.utils.imports.universal.check_package` | دالة |
| `كولا_وتيلس_يمبورتس_ونيفيرسال_ريس_باكاج_ميسينج_خطأ` | `coola.utils.imports.universal.raise_package_missing_error` | دالة |
| `كولا_وتيلس_يمبورتس_ونيفيرسال_مزخرف_باكاج_افيلابل` | `coola.utils.imports.universal.decorator_package_available` | دالة |
| `كولا_وتيلس_ينتروسبيكتيون_تشيك_نوت_لامبدا_فونكتيون` | `coola.utils.introspection.check_not_lambda_function` | دالة |
| `كولا_وتيلس_ينتروسبيكتيون_جلب_فولي_كواليفيد_اسم` | `coola.utils.introspection.get_fully_qualified_name` | دالة |
| `كولا_وتيلس_ينتروسبيكتيون_جلب_كل_تشيلد_كلاسيس` | `coola.utils.introspection.get_all_child_classes` | دالة |
| `كولا_وتيلس_ينتروسبيكتيون_هل_لامبدا_فونكتيون` | `coola.utils.introspection.is_lambda_function` | دالة |
| `كولا_وتيلس_ينف_فارس_تشيك_ينف_فارس` | `coola.utils.env_vars.check_env_vars` | دالة |
| `كولا_وتيلس_ينف_فارس_تيمب_ينف_فارس` | `coola.utils.env_vars.temp_env_vars` | دالة |
| `كولا_وتيلس_ينف_فارس_جلب_ريكويريد_ينف_فار` | `coola.utils.env_vars.get_required_env_var` | دالة |
| `كولا_ديسبلي_بيدانتيك_TYPE_تشيكينج` | `coola.display.pydantic.TYPE_CHECKING` | ثابت |
| `كولا_ريدوسير_وتيلس_TYPE_تشيكينج` | `coola.reducer.utils.TYPE_CHECKING` | ثابت |
| `كولا_فاكتوري_ريسولف_وبجيكت_تارجيت` | `coola.factory.resolve.OBJECT_TARGET` | ثابت |
| `كولا_فاكتوري_كونستانتس_وبجيكت_INIT` | `coola.factory.constants.OBJECT_INIT` | ثابت |
| `كولا_فاكتوري_كونستانتس_وبجيكت_تارجيت` | `coola.factory.constants.OBJECT_TARGET` | ثابت |
| `كولا_فاكتوري_وبجيكت_INIT` | `coola.factory.OBJECT_INIT` | ثابت |
| `كولا_فاكتوري_وبجيكت_تارجيت` | `coola.factory.OBJECT_TARGET` | ثابت |
| `كولا_فاكتوري_ينستانتياتيون_TYPE_تشيكينج` | `coola.factory.instantiation.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_إحصاءات_TYPE_تشيكينج` | `coola.utils.stats.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_اري_TYPE_تشيكينج` | `coola.utils.array.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_باتشينج_TYPE_تشيكينج` | `coola.utils.batching.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_باسورد_MAX_باسورد_طول` | `coola.utils.password.MAX_PASSWORD_LENGTH` | ثابت |
| `كولا_وتيلس_بلوم_صفّي_TYPE_تشيكينج` | `coola.utils.bloom_filter.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_تاريخ_افتراضي_DATE_فورمات` | `coola.utils.date.DEFAULT_DATE_FORMAT` | ثابت |
| `كولا_وتيلس_تيمينج_TYPE_تشيكينج` | `coola.utils.timing.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_تينسور_TYPE_تشيكينج` | `coola.utils.tensor.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_فالباك_تورتش_TYPE_تشيكينج` | `coola.utils.fallback.torch.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_فالباك_فاكتوري_TYPE_تشيكينج` | `coola.utils.fallback.factory.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_فورمات_TYPE_تشيكينج` | `coola.utils.format.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_فيرسيون_TYPE_تشيكينج` | `coola.utils.version.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_مابينج_TYPE_تشيكينج` | `coola.utils.mapping.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_مسار_TYPE_تشيكينج` | `coola.utils.path.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_باكاجينج_TYPE_تشيكينج` | `coola.utils.imports.packaging.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_بانداس_TYPE_تشيكينج` | `coola.utils.imports.pandas.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_بولارس_TYPE_تشيكينج` | `coola.utils.imports.polars.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_بيارو_TYPE_تشيكينج` | `coola.utils.imports.pyarrow.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_بيدانتيك_TYPE_تشيكينج` | `coola.utils.imports.pydantic.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_تورتش_TYPE_تشيكينج` | `coola.utils.imports.torch.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_تورتش_نومبي_TYPE_تشيكينج` | `coola.utils.imports.torch_numpy.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_جاكس_TYPE_تشيكينج` | `coola.utils.imports.jax.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_ريتش_TYPE_تشيكينج` | `coola.utils.imports.rich.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_كساري_TYPE_تشيكينج` | `coola.utils.imports.xarray.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_كولورلوج_TYPE_تشيكينج` | `coola.utils.imports.colorlog.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_نومبي_TYPE_تشيكينج` | `coola.utils.imports.numpy.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_يمبورتس_ونيفيرسال_TYPE_تشيكينج` | `coola.utils.imports.universal.TYPE_CHECKING` | ثابت |
| `كولا_وتيلس_ينف_فارس_TYPE_تشيكينج` | `coola.utils.env_vars.TYPE_CHECKING` | ثابت |
