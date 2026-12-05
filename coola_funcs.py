"""مولّد تلقائياً — مكتبة coola لـ APL.

مكتبة coola للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coola، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COOLA_FUNCS = {
    "كولا_ديسبلي_بيدانتيك_ريبر_بيدانتيك_موديل": "coola.display.pydantic.repr_pydantic_model",
    "كولا_ديسبلي_بيدانتيك_سيكريت_فيلد_ناميس": "coola.display.pydantic.secret_field_names",
    "كولا_ديسبلي_بيدانتيك_نص_بيدانتيك_موديل": "coola.display.pydantic.str_pydantic_model",
    "كولا_ديسبلي_كولورلوج_كونفيجور_كولورلوج_تسجيل": "coola.display.colorlog.configure_colorlog_logging",
    "كولا_ديسبلي_ميكسين_أساس_ديسبلي_ميكسين": "coola.display.mixin.BaseDisplayMixin",
    "كولا_ديسبلي_ميكسين_مولتيلين_ديسبلي_ميكسين": "coola.display.mixin.MultilineDisplayMixin",
    "كولا_ديسبلي_ميكسين_ينلين_ديسبلي_ميكسين": "coola.display.mixin.InlineDisplayMixin",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير": "coola.reducer.base.BaseBasicReducer",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_أدنى": "coola.reducer.base.BaseBasicReducer.min",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_أقصى": "coola.reducer.base.BaseBasicReducer.max",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_ستد": "coola.reducer.base.BaseBasicReducer.std",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_كوانتيل": "coola.reducer.base.BaseBasicReducer.quantile",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_متوسط": "coola.reducer.base.BaseBasicReducer.mean",
    "كولا_ريدوسير_أساس_أساس_باسيك_ريدوسير_وسيط": "coola.reducer.base.BaseBasicReducer.median",
    "كولا_ريدوسير_أساس_أساس_ريدوسير": "coola.reducer.base.BaseReducer",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_أدنى": "coola.reducer.base.BaseReducer.min",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_أقصى": "coola.reducer.base.BaseReducer.max",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_رتّب": "coola.reducer.base.BaseReducer.sort",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_ستد": "coola.reducer.base.BaseReducer.std",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_كوانتيل": "coola.reducer.base.BaseReducer.quantile",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_متوسط": "coola.reducer.base.BaseReducer.mean",
    "كولا_ريدوسير_أساس_أساس_ريدوسير_وسيط": "coola.reducer.base.BaseReducer.median",
    "كولا_ريدوسير_أساس_يمبتي_تسلسل_خطأ": "coola.reducer.base.EmptySequenceError",
    "كولا_ريدوسير_تورتش_تورتش_ريدوسير": "coola.reducer.torch.TorchReducer",
    "كولا_ريدوسير_تورتش_تورتش_ريدوسير_رتّب": "coola.reducer.torch.TorchReducer.sort",
    "كولا_ريدوسير_ناتيف_ناتيف_ريدوسير": "coola.reducer.native.NativeReducer",
    "كولا_ريدوسير_ناتيف_ناتيف_ريدوسير_رتّب": "coola.reducer.native.NativeReducer.sort",
    "كولا_ريدوسير_نومبي_نومبي_ريدوسير": "coola.reducer.numpy.NumpyReducer",
    "كولا_ريدوسير_نومبي_نومبي_ريدوسير_رتّب": "coola.reducer.numpy.NumpyReducer.sort",
    "كولا_ريدوسير_وتيلس_اوتو_ريدوسير": "coola.reducer.utils.auto_reducer",
    "كولا_فاكتوري_ريسولف_ريسولف_وبجيكت": "coola.factory.resolve.resolve_object",
    "كولا_فاكتوري_ريسولف_فاكتوري": "coola.factory.resolve.factory",
    "كولا_فاكتوري_ينستانتياتيون_يمبورت_وبجيكت": "coola.factory.instantiation.import_object",
    "كولا_فاكتوري_ينستانتياتيون_ينستانتيات_وبجيكت": "coola.factory.instantiation.instantiate_object",
    "كولا_وتيلس_إحصاءات_كوانتيل": "coola.utils.stats.quantile",
    "كولا_وتيلس_اري_إلى_اري": "coola.utils.array.to_array",
    "كولا_وتيلس_باتشينج_باتشيفي": "coola.utils.batching.batchify",
    "كولا_وتيلس_باسورد_جلب_باسورد": "coola.utils.password.get_password",
    "كولا_وتيلس_بلوم_صفّي_بلوم_صفّي": "coola.utils.bloom_filter.BloomFilter",
    "كولا_وتيلس_بلوم_صفّي_بلوم_صفّي_أضف_اند_تشيك": "coola.utils.bloom_filter.BloomFilter.add_and_check",
    "كولا_وتيلس_تاريخ_إلى_تاريخ": "coola.utils.date.to_date",
    "كولا_وتيلس_تاريخ_إلى_تاريخ_ووقت": "coola.utils.date.to_datetime",
    "كولا_وتيلس_تاريخ_جلب_تودي_تاريخ": "coola.utils.date.get_today_date",
    "كولا_وتيلس_تيمينج_تيميبلوك": "coola.utils.timing.timeblock",
    "كولا_وتيلس_تيمينج_تيمينج_نتيجة": "coola.utils.timing.TimingResult",
    "كولا_وتيلس_تينسور_إلى_تينسور": "coola.utils.tensor.to_tensor",
    "كولا_وتيلس_سيكريت_ماسك_سيكريت": "coola.utils.secret.mask_secret",
    "كولا_وتيلس_فالباك_فاكتوري_ماك_فاك_فونكتيون": "coola.utils.fallback.factory.make_fake_function",
    "كولا_وتيلس_فالباك_فاكتوري_ماك_فاك_كلاس": "coola.utils.fallback.factory.make_fake_class",
    "كولا_وتيلس_فورمات_جد_بيست_بيت_ونيت": "coola.utils.format.find_best_byte_unit",
    "كولا_وتيلس_فورمات_ريبر_تسلسل": "coola.utils.format.repr_sequence",
    "كولا_وتيلس_فورمات_ريبر_تسلسل_سطر": "coola.utils.format.repr_sequence_line",
    "كولا_وتيلس_فورمات_ريبر_مابينج": "coola.utils.format.repr_mapping",
    "كولا_وتيلس_فورمات_ريبر_مابينج_سطر": "coola.utils.format.repr_mapping_line",
    "كولا_وتيلس_فورمات_ريبر_يندينت": "coola.utils.format.repr_indent",
    "كولا_وتيلس_فورمات_ماك_بار": "coola.utils.format.make_bar",
    "كولا_وتيلس_فورمات_نص_تسلسل": "coola.utils.format.str_sequence",
    "كولا_وتيلس_فورمات_نص_تسلسل_سطر": "coola.utils.format.str_sequence_line",
    "كولا_وتيلس_فورمات_نص_مابينج": "coola.utils.format.str_mapping",
    "كولا_وتيلس_فورمات_نص_مابينج_سطر": "coola.utils.format.str_mapping_line",
    "كولا_وتيلس_فورمات_نص_هومان_بيت_حجم": "coola.utils.format.str_human_byte_size",
    "كولا_وتيلس_فورمات_نص_وقت_هومان": "coola.utils.format.str_time_human",
    "كولا_وتيلس_فورمات_نص_يندينت": "coola.utils.format.str_indent",
    "كولا_وتيلس_فيرسيون_كومبار_فيرسيون": "coola.utils.version.compare_version",
    "كولا_وتيلس_كونفيرسيون_إلى_جسونابل": "coola.utils.conversion.to_jsonable",
    "كولا_وتيلس_مابينج_رتّب_حسب_قيم": "coola.utils.mapping.sort_by_values",
    "كولا_وتيلس_مابينج_رتّب_حسب_مفاتيح": "coola.utils.mapping.sort_by_keys",
    "كولا_وتيلس_مسار_جد_روت_باكاج_بارينت": "coola.utils.path.find_root_package_parent",
    "كولا_وتيلس_مسار_سانيتيز_مسار": "coola.utils.path.sanitize_path",
    "كولا_وتيلس_مسار_وركينج_ديريكتوري": "coola.utils.path.working_directory",
    "كولا_وتيلس_نص_احذف_يمبتي_أسطر": "coola.utils.string.remove_empty_lines",
    "كولا_وتيلس_نص_ترونكات_نص": "coola.utils.string.truncate_str",
    "كولا_وتيلس_نص_حرف_ديف_سوماري": "coola.utils.string.char_diff_summary",
    "كولا_وتيلس_نص_ديف_ونيفيد_ديف": "coola.utils.text_diff.unified_diff",
    "كولا_وتيلس_نص_سلوجيفي": "coola.utils.string.slugify",
    "كولا_وتيلس_نص_عدد_أسطر": "coola.utils.string.count_lines",
    "كولا_وتيلس_يمبورتس_باكاجينج_باكاجينج_افيلابل": "coola.utils.imports.packaging.packaging_available",
    "كولا_وتيلس_يمبورتس_باكاجينج_تشيك_باكاجينج": "coola.utils.imports.packaging.check_packaging",
    "كولا_وتيلس_يمبورتس_باكاجينج_ريس_باكاجينج_ميسينج_خطأ": "coola.utils.imports.packaging.raise_packaging_missing_error",
    "كولا_وتيلس_يمبورتس_بانداس_بانداس_افيلابل": "coola.utils.imports.pandas.pandas_available",
    "كولا_وتيلس_يمبورتس_بانداس_تشيك_بانداس": "coola.utils.imports.pandas.check_pandas",
    "كولا_وتيلس_يمبورتس_بانداس_ريس_بانداس_ميسينج_خطأ": "coola.utils.imports.pandas.raise_pandas_missing_error",
    "كولا_وتيلس_يمبورتس_بولارس_بولارس_افيلابل": "coola.utils.imports.polars.polars_available",
    "كولا_وتيلس_يمبورتس_بولارس_تشيك_بولارس": "coola.utils.imports.polars.check_polars",
    "كولا_وتيلس_يمبورتس_بولارس_ريس_بولارس_ميسينج_خطأ": "coola.utils.imports.polars.raise_polars_missing_error",
    "كولا_وتيلس_يمبورتس_بيارو_بيارو_افيلابل": "coola.utils.imports.pyarrow.pyarrow_available",
    "كولا_وتيلس_يمبورتس_بيارو_تشيك_بيارو": "coola.utils.imports.pyarrow.check_pyarrow",
    "كولا_وتيلس_يمبورتس_بيارو_ريس_بيارو_ميسينج_خطأ": "coola.utils.imports.pyarrow.raise_pyarrow_missing_error",
    "كولا_وتيلس_يمبورتس_بيدانتيك_بيدانتيك_افيلابل": "coola.utils.imports.pydantic.pydantic_available",
    "كولا_وتيلس_يمبورتس_بيدانتيك_تشيك_بيدانتيك": "coola.utils.imports.pydantic.check_pydantic",
    "كولا_وتيلس_يمبورتس_بيدانتيك_ريس_بيدانتيك_ميسينج_خطأ": "coola.utils.imports.pydantic.raise_pydantic_missing_error",
    "كولا_وتيلس_يمبورتس_تورتش_تشيك_تورتش": "coola.utils.imports.torch.check_torch",
    "كولا_وتيلس_يمبورتس_تورتش_تورتش_افيلابل": "coola.utils.imports.torch.torch_available",
    "كولا_وتيلس_يمبورتس_تورتش_ريس_تورتش_ميسينج_خطأ": "coola.utils.imports.torch.raise_torch_missing_error",
    "كولا_وتيلس_يمبورتس_تورتش_نومبي_تشيك_تورتش_نومبي": "coola.utils.imports.torch_numpy.check_torch_numpy",
    "كولا_وتيلس_يمبورتس_تورتش_نومبي_تورتش_نومبي_افيلابل": "coola.utils.imports.torch_numpy.torch_numpy_available",
    "كولا_وتيلس_يمبورتس_جاكس_تشيك_جاكس": "coola.utils.imports.jax.check_jax",
    "كولا_وتيلس_يمبورتس_جاكس_جاكس_افيلابل": "coola.utils.imports.jax.jax_available",
    "كولا_وتيلس_يمبورتس_جاكس_ريس_جاكس_ميسينج_خطأ": "coola.utils.imports.jax.raise_jax_missing_error",
    "كولا_وتيلس_يمبورتس_ريتش_تشيك_ريتش": "coola.utils.imports.rich.check_rich",
    "كولا_وتيلس_يمبورتس_ريتش_ريتش_افيلابل": "coola.utils.imports.rich.rich_available",
    "كولا_وتيلس_يمبورتس_ريتش_ريس_ريتش_ميسينج_خطأ": "coola.utils.imports.rich.raise_rich_missing_error",
    "كولا_وتيلس_يمبورتس_كساري_تشيك_كساري": "coola.utils.imports.xarray.check_xarray",
    "كولا_وتيلس_يمبورتس_كساري_ريس_كساري_ميسينج_خطأ": "coola.utils.imports.xarray.raise_xarray_missing_error",
    "كولا_وتيلس_يمبورتس_كساري_كساري_افيلابل": "coola.utils.imports.xarray.xarray_available",
    "كولا_وتيلس_يمبورتس_كسول_كسول_مودول": "coola.utils.imports.lazy.LazyModule",
    "كولا_وتيلس_يمبورتس_كسول_كسول_يمبورت": "coola.utils.imports.lazy.lazy_import",
    "كولا_وتيلس_يمبورتس_كولورلوج_تشيك_كولورلوج": "coola.utils.imports.colorlog.check_colorlog",
    "كولا_وتيلس_يمبورتس_كولورلوج_ريس_كولورلوج_ميسينج_خطأ": "coola.utils.imports.colorlog.raise_colorlog_missing_error",
    "كولا_وتيلس_يمبورتس_كولورلوج_كولورلوج_افيلابل": "coola.utils.imports.colorlog.colorlog_available",
    "كولا_وتيلس_يمبورتس_نومبي_تشيك_نومبي": "coola.utils.imports.numpy.check_numpy",
    "كولا_وتيلس_يمبورتس_نومبي_ريس_نومبي_ميسينج_خطأ": "coola.utils.imports.numpy.raise_numpy_missing_error",
    "كولا_وتيلس_يمبورتس_نومبي_نومبي_افيلابل": "coola.utils.imports.numpy.numpy_available",
    "كولا_وتيلس_يمبورتس_ونيفيرسال_تشيك_باكاج": "coola.utils.imports.universal.check_package",
    "كولا_وتيلس_يمبورتس_ونيفيرسال_ريس_باكاج_ميسينج_خطأ": "coola.utils.imports.universal.raise_package_missing_error",
    "كولا_وتيلس_يمبورتس_ونيفيرسال_مزخرف_باكاج_افيلابل": "coola.utils.imports.universal.decorator_package_available",
    "كولا_وتيلس_ينتروسبيكتيون_تشيك_نوت_لامبدا_فونكتيون": "coola.utils.introspection.check_not_lambda_function",
    "كولا_وتيلس_ينتروسبيكتيون_جلب_فولي_كواليفيد_اسم": "coola.utils.introspection.get_fully_qualified_name",
    "كولا_وتيلس_ينتروسبيكتيون_جلب_كل_تشيلد_كلاسيس": "coola.utils.introspection.get_all_child_classes",
    "كولا_وتيلس_ينتروسبيكتيون_هل_لامبدا_فونكتيون": "coola.utils.introspection.is_lambda_function",
    "كولا_وتيلس_ينف_فارس_تشيك_ينف_فارس": "coola.utils.env_vars.check_env_vars",
    "كولا_وتيلس_ينف_فارس_تيمب_ينف_فارس": "coola.utils.env_vars.temp_env_vars",
    "كولا_وتيلس_ينف_فارس_جلب_ريكويريد_ينف_فار": "coola.utils.env_vars.get_required_env_var",
}

COOLA_CONSTS = {
    "كولا_ديسبلي_بيدانتيك_TYPE_تشيكينج": "coola.display.pydantic.TYPE_CHECKING",
    "كولا_ريدوسير_وتيلس_TYPE_تشيكينج": "coola.reducer.utils.TYPE_CHECKING",
    "كولا_فاكتوري_ريسولف_وبجيكت_تارجيت": "coola.factory.resolve.OBJECT_TARGET",
    "كولا_فاكتوري_كونستانتس_وبجيكت_INIT": "coola.factory.constants.OBJECT_INIT",
    "كولا_فاكتوري_كونستانتس_وبجيكت_تارجيت": "coola.factory.constants.OBJECT_TARGET",
    "كولا_فاكتوري_وبجيكت_INIT": "coola.factory.OBJECT_INIT",
    "كولا_فاكتوري_وبجيكت_تارجيت": "coola.factory.OBJECT_TARGET",
    "كولا_فاكتوري_ينستانتياتيون_TYPE_تشيكينج": "coola.factory.instantiation.TYPE_CHECKING",
    "كولا_وتيلس_إحصاءات_TYPE_تشيكينج": "coola.utils.stats.TYPE_CHECKING",
    "كولا_وتيلس_اري_TYPE_تشيكينج": "coola.utils.array.TYPE_CHECKING",
    "كولا_وتيلس_باتشينج_TYPE_تشيكينج": "coola.utils.batching.TYPE_CHECKING",
    "كولا_وتيلس_باسورد_MAX_باسورد_طول": "coola.utils.password.MAX_PASSWORD_LENGTH",
    "كولا_وتيلس_بلوم_صفّي_TYPE_تشيكينج": "coola.utils.bloom_filter.TYPE_CHECKING",
    "كولا_وتيلس_تاريخ_افتراضي_DATE_فورمات": "coola.utils.date.DEFAULT_DATE_FORMAT",
    "كولا_وتيلس_تيمينج_TYPE_تشيكينج": "coola.utils.timing.TYPE_CHECKING",
    "كولا_وتيلس_تينسور_TYPE_تشيكينج": "coola.utils.tensor.TYPE_CHECKING",
    "كولا_وتيلس_فالباك_تورتش_TYPE_تشيكينج": "coola.utils.fallback.torch.TYPE_CHECKING",
    "كولا_وتيلس_فالباك_فاكتوري_TYPE_تشيكينج": "coola.utils.fallback.factory.TYPE_CHECKING",
    "كولا_وتيلس_فورمات_TYPE_تشيكينج": "coola.utils.format.TYPE_CHECKING",
    "كولا_وتيلس_فيرسيون_TYPE_تشيكينج": "coola.utils.version.TYPE_CHECKING",
    "كولا_وتيلس_مابينج_TYPE_تشيكينج": "coola.utils.mapping.TYPE_CHECKING",
    "كولا_وتيلس_مسار_TYPE_تشيكينج": "coola.utils.path.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_باكاجينج_TYPE_تشيكينج": "coola.utils.imports.packaging.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_بانداس_TYPE_تشيكينج": "coola.utils.imports.pandas.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_بولارس_TYPE_تشيكينج": "coola.utils.imports.polars.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_بيارو_TYPE_تشيكينج": "coola.utils.imports.pyarrow.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_بيدانتيك_TYPE_تشيكينج": "coola.utils.imports.pydantic.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_تورتش_TYPE_تشيكينج": "coola.utils.imports.torch.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_تورتش_نومبي_TYPE_تشيكينج": "coola.utils.imports.torch_numpy.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_جاكس_TYPE_تشيكينج": "coola.utils.imports.jax.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_ريتش_TYPE_تشيكينج": "coola.utils.imports.rich.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_كساري_TYPE_تشيكينج": "coola.utils.imports.xarray.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_كولورلوج_TYPE_تشيكينج": "coola.utils.imports.colorlog.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_نومبي_TYPE_تشيكينج": "coola.utils.imports.numpy.TYPE_CHECKING",
    "كولا_وتيلس_يمبورتس_ونيفيرسال_TYPE_تشيكينج": "coola.utils.imports.universal.TYPE_CHECKING",
    "كولا_وتيلس_ينف_فارس_TYPE_تشيكينج": "coola.utils.env_vars.TYPE_CHECKING",
}

IMPORT_MODULES = ['coola', 'coola.display.colorlog', 'coola.display.mixin', 'coola.display.pydantic', 'coola.factory', 'coola.factory.constants', 'coola.factory.instantiation', 'coola.factory.resolve', 'coola.reducer.base', 'coola.reducer.native', 'coola.reducer.numpy', 'coola.reducer.torch', 'coola.reducer.utils', 'coola.utils.array', 'coola.utils.batching', 'coola.utils.bloom_filter', 'coola.utils.conversion', 'coola.utils.date', 'coola.utils.env_vars', 'coola.utils.fallback.factory', 'coola.utils.fallback.torch', 'coola.utils.format', 'coola.utils.imports.colorlog', 'coola.utils.imports.jax', 'coola.utils.imports.lazy', 'coola.utils.imports.numpy', 'coola.utils.imports.packaging', 'coola.utils.imports.pandas', 'coola.utils.imports.polars', 'coola.utils.imports.pyarrow', 'coola.utils.imports.pydantic', 'coola.utils.imports.rich', 'coola.utils.imports.torch', 'coola.utils.imports.torch_numpy', 'coola.utils.imports.universal', 'coola.utils.imports.xarray', 'coola.utils.introspection', 'coola.utils.mapping', 'coola.utils.password', 'coola.utils.path', 'coola.utils.secret', 'coola.utils.stats', 'coola.utils.string', 'coola.utils.tensor', 'coola.utils.text_diff', 'coola.utils.timing', 'coola.utils.version']
IMPORT_CHECK = r"(?<![\w.])(?:coola)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COOLA_HELP = [
    "# coola - مكتبة coola للغة APL",
]

_COOLA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coola_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COOLA_CONSTS:
        return COOLA_CONSTS[word]
    if word in COOLA_FUNCS:
        return COOLA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COOLA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COOLA_TOKEN.sub(_coola_replace, text)
