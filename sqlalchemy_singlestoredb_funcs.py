"""مولّد تلقائياً — مكتبة sqlalchemy_singlestoredb لـ APL.

مكتبة sqlalchemy_singlestoredb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_singlestoredb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_SINGLESTOREDB_FUNCS = {
    "سقلالتشيمي_سينجليستوريدب_أساس_اري": "sqlalchemy_singlestoredb.base.Array",
    "سقلالتشيمي_سينجليستوريدب_أساس_ريندير_اس_نص": "sqlalchemy_singlestoredb.base.render_as_string",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DBDDL_كومبيلير": "sqlalchemy_singlestoredb.base.SingleStoreDBDDLCompiler",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DBDDL_كومبيلير_بوست_إنشاء_تابل": "sqlalchemy_singlestoredb.base.SingleStoreDBDDLCompiler.post_create_table",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DBDDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون": "sqlalchemy_singlestoredb.base.SingleStoreDBDDLCompiler.get_column_specification",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DBDDL_كومبيلير_فيسيت_إنشاء_تابل": "sqlalchemy_singlestoredb.base.SingleStoreDBDDLCompiler.visit_create_table",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_إنشاء_كونيكت_ارجس": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.create_connect_args",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_جلب_افتراضي_يسولاتيون_ليفيل": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.get_default_isolation_level",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_جلب_تابل_خيارات": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.get_table_options",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_دبابي": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.dbapi",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_دو_بينج": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.do_ping",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_دو_رولباك": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.do_rollback",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_عند_كونيكت": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.on_connect",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_هل_ديسكونيكت": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.is_disconnect",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_يمبورت_دبابي": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.import_dbapi",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_دياليكت_ينيتياليز": "sqlalchemy_singlestoredb.base.SingleStoreDBDialect.initialize",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير_بوست_بروسيس_نص": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler.post_process_text",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير_فيسيت_اري": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler.visit_array",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير_فيسيت_بريماري_مفتاح_كونسترينت": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler.visit_primary_key_constraint",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير_فيسيت_تيبيكلاوس": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler.visit_typeclause",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير_فيسيت_تيكستكلاوس": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler.visit_textclause",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_كومبيلير_فيسيت_كاست": "sqlalchemy_singlestoredb.base.SingleStoreDBCompiler.visit_cast",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_نوع_كومبيلير": "sqlalchemy_singlestoredb.base.SingleStoreDBTypeCompiler",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_نوع_كومبيلير_فيسيت_تاريخ_ووقت": "sqlalchemy_singlestoredb.base.SingleStoreDBTypeCompiler.visit_DATETIME",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_نوع_كومبيلير_فيسيت_تيميستامب": "sqlalchemy_singlestoredb.base.SingleStoreDBTypeCompiler.visit_TIMESTAMP",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_نوع_كومبيلير_فيسيت_فيكتور": "sqlalchemy_singlestoredb.base.SingleStoreDBTypeCompiler.visit_VECTOR",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_يدينتيفير_بريبارير": "sqlalchemy_singlestoredb.base.SingleStoreDBIdentifierPreparer",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_يكسيكوتيون_كونتيكست": "sqlalchemy_singlestoredb.base.SingleStoreDBExecutionContext",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_يكسيكوتيون_كونتيكست_إنشاء_سيرفير_سيد_كورسور": "sqlalchemy_singlestoredb.base.SingleStoreDBExecutionContext.create_server_side_cursor",
    "سقلالتشيمي_سينجليستوريدب_أساس_سينجل_ستور_DB_يكسيكوتيون_كونتيكست_هاندل_دبابي_استثناء": "sqlalchemy_singlestoredb.base.SingleStoreDBExecutionContext.handle_dbapi_exception",
    "سقلالتشيمي_سينجليستوريدب_أساس_كاس_ينسينسيتيف_قاموس": "sqlalchemy_singlestoredb.base.CaseInsensitiveDict",
    "سقلالتشيمي_سينجليستوريدب_أساس_كاس_ينسينسيتيف_قاموس_جلب": "sqlalchemy_singlestoredb.base.CaseInsensitiveDict.get",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_JSON": "sqlalchemy_singlestoredb.dtypes.JSON",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_JSON_نتيجة_بروسيسور": "sqlalchemy_singlestoredb.dtypes.JSON.result_processor",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور": "sqlalchemy_singlestoredb.dtypes.VECTOR",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_نتيجة_بروسيسور": "sqlalchemy_singlestoredb.dtypes.VECTOR.result_processor",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_تابل_نوع": "sqlalchemy_singlestoredb.ddlelement.TableType",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_رتّب_مفتاح": "sqlalchemy_singlestoredb.ddlelement.SortKey",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_رتّب_مفتاح_اسك": "sqlalchemy_singlestoredb.ddlelement.SortKey.asc",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_رتّب_مفتاح_ديسك": "sqlalchemy_singlestoredb.ddlelement.SortKey.desc",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_رو_ستور": "sqlalchemy_singlestoredb.ddlelement.RowStore",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_شارد_مفتاح": "sqlalchemy_singlestoredb.ddlelement.ShardKey",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_شارد_مفتاح_اسك": "sqlalchemy_singlestoredb.ddlelement.ShardKey.asc",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_شارد_مفتاح_ديسك": "sqlalchemy_singlestoredb.ddlelement.ShardKey.desc",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_فول_نص_فهرس": "sqlalchemy_singlestoredb.ddlelement.FullTextIndex",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_فول_نص_فهرس_اسك": "sqlalchemy_singlestoredb.ddlelement.FullTextIndex.asc",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_فول_نص_فهرس_ديسك": "sqlalchemy_singlestoredb.ddlelement.FullTextIndex.desc",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_فيكتور_مفتاح": "sqlalchemy_singlestoredb.ddlelement.VectorKey",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كولومن_جمّع": "sqlalchemy_singlestoredb.ddlelement.ColumnGroup",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كولومن_ستور": "sqlalchemy_singlestoredb.ddlelement.ColumnStore",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كومبيل_رتّب_مفتاح": "sqlalchemy_singlestoredb.ddlelement.compile_sort_key",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كومبيل_شارد_مفتاح": "sqlalchemy_singlestoredb.ddlelement.compile_shard_key",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كومبيل_فولتيكست_فهرس": "sqlalchemy_singlestoredb.ddlelement.compile_fulltext_index",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كومبيل_فيكتور_مفتاح": "sqlalchemy_singlestoredb.ddlelement.compile_vector_key",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كومبيل_كولومن_جمّع": "sqlalchemy_singlestoredb.ddlelement.compile_column_group",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_كومبيل_مولتي_قيمة_فهرس": "sqlalchemy_singlestoredb.ddlelement.compile_multi_value_index",
    "سقلالتشيمي_سينجليستوريدب_دليليمينت_مولتي_قيمة_فهرس": "sqlalchemy_singlestoredb.ddlelement.MultiValueIndex",
    "سقلالتشيمي_سينجليستوريدب_ريفليكتيون_سينجل_ستور_DB_تابل_ديفينيتيون_بارسير": "sqlalchemy_singlestoredb.reflection.SingleStoreDBTableDefinitionParser",
    "سقلالتشيمي_سينجليستوريدب_ريفليكتيون_سينجل_ستور_DB_تابل_ديفينيتيون_بارسير_بارس": "sqlalchemy_singlestoredb.reflection.SingleStoreDBTableDefinitionParser.parse",
    "سقلالتشيمي_سينجليستوريدب_ريفليكتيون_كلينوب_نص": "sqlalchemy_singlestoredb.reflection.cleanup_text",
    "سقلالتشيمي_سينجليستوريدب_كولومن_بيرسيستيد_كولومن": "sqlalchemy_singlestoredb.column.PersistedColumn",
    "سقلالتشيمي_سينجليستوريدب_كومبات_جلب_أدرج_كلاس": "sqlalchemy_singlestoredb.compat.get_insert_class",
    "سقلالتشيمي_سينجليستوريدب_كومبات_جلب_احذف_كلاس": "sqlalchemy_singlestoredb.compat.get_delete_class",
    "سقلالتشيمي_سينجليستوريدب_كومبات_جلب_حدّث_كلاس": "sqlalchemy_singlestoredb.compat.get_update_class",
    "سقلالتشيمي_سينجليستوريدب_كومبات_جلب_دياليكت_اتريبوت": "sqlalchemy_singlestoredb.compat.get_dialect_attribute",
    "سقلالتشيمي_سينجليستوريدب_كومبات_جلب_دياليكت_فيتوريس": "sqlalchemy_singlestoredb.compat.get_dialect_features",
    "سقلالتشيمي_سينجليستوريدب_كومبات_جلب_سقلالتشيمي_فيرسيون": "sqlalchemy_singlestoredb.compat.get_sqlalchemy_version",
    "سقلالتشيمي_سينجليستوريدب_كومبات_سوبورتس_ستاتيمينت_ذاكرة_مؤقتة": "sqlalchemy_singlestoredb.compat.supports_statement_cache",
    "سقلالتشيمي_سينجليستوريدب_كومبات_ضبط_دياليكت_اتريبوت": "sqlalchemy_singlestoredb.compat.set_dialect_attribute",
    "سقلالتشيمي_سينجليستوريدب_كومبات_ماك_ذاكرة_مؤقتة_مفتاح": "sqlalchemy_singlestoredb.compat.make_cache_key",
    "سقلالتشيمي_سينجليستوريدب_كومبات_وارن_فيرسيون_كومباتيبيليتي": "sqlalchemy_singlestoredb.compat.warn_version_compatibility",
    "سقلالتشيمي_سينجليستوريدب_كومبات_يملك_فيتور": "sqlalchemy_singlestoredb.compat.has_feature",
}

SQLALCHEMY_SINGLESTOREDB_CONSTS = {
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_HAS_CACHE_KEY": "sqlalchemy_singlestoredb.dtypes.HAS_CACHE_KEY",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_F16": "sqlalchemy_singlestoredb.dtypes.VECTOR.F16",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_F32": "sqlalchemy_singlestoredb.dtypes.VECTOR.F32",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_F64": "sqlalchemy_singlestoredb.dtypes.VECTOR.F64",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_I16": "sqlalchemy_singlestoredb.dtypes.VECTOR.I16",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_I32": "sqlalchemy_singlestoredb.dtypes.VECTOR.I32",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_I64": "sqlalchemy_singlestoredb.dtypes.VECTOR.I64",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_I8": "sqlalchemy_singlestoredb.dtypes.VECTOR.I8",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_INT16": "sqlalchemy_singlestoredb.dtypes.VECTOR.INT16",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_INT32": "sqlalchemy_singlestoredb.dtypes.VECTOR.INT32",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_INT64": "sqlalchemy_singlestoredb.dtypes.VECTOR.INT64",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_INT8": "sqlalchemy_singlestoredb.dtypes.VECTOR.INT8",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_فلوت16": "sqlalchemy_singlestoredb.dtypes.VECTOR.FLOAT16",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_فلوت32": "sqlalchemy_singlestoredb.dtypes.VECTOR.FLOAT32",
    "سقلالتشيمي_سينجليستوريدب_دتيبيس_فيكتور_فلوت64": "sqlalchemy_singlestoredb.dtypes.VECTOR.FLOAT64",
    "سقلالتشيمي_سينجليستوريدب_كومبات_HAS_CACHE_KEY": "sqlalchemy_singlestoredb.compat.HAS_CACHE_KEY",
    "سقلالتشيمي_سينجليستوريدب_كومبات_TYPE_تشيكينج": "sqlalchemy_singlestoredb.compat.TYPE_CHECKING",
    "سقلالتشيمي_سينجليستوريدب_كومبات_سقلالتشيمي_1_4": "sqlalchemy_singlestoredb.compat.SQLALCHEMY_1_4",
    "سقلالتشيمي_سينجليستوريدب_كومبات_سقلالتشيمي_2_0": "sqlalchemy_singlestoredb.compat.SQLALCHEMY_2_0",
}

IMPORT_MODULES = ['sqlalchemy_singlestoredb', 'sqlalchemy_singlestoredb.base', 'sqlalchemy_singlestoredb.column', 'sqlalchemy_singlestoredb.compat', 'sqlalchemy_singlestoredb.ddlelement', 'sqlalchemy_singlestoredb.dtypes', 'sqlalchemy_singlestoredb.reflection']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_singlestoredb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_SINGLESTOREDB_HELP = [
    "# sqlalchemy_singlestoredb - مكتبة sqlalchemy_singlestoredb للغة APL",
]

_SQLALCHEMY_SINGLESTOREDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_singlestoredb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_SINGLESTOREDB_CONSTS:
        return SQLALCHEMY_SINGLESTOREDB_CONSTS[word]
    if word in SQLALCHEMY_SINGLESTOREDB_FUNCS:
        return SQLALCHEMY_SINGLESTOREDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_SINGLESTOREDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_SINGLESTOREDB_TOKEN.sub(_sqlalchemy_singlestoredb_replace, text)
