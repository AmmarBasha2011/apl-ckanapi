"""مولّد تلقائياً — مكتبة ckanapi لـ APL.

مكتبة ckanapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ckanapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CKANAPI_FUNCS = {
    "كانابي_تيستابكان_تيست_اب_CKAN": "ckanapi.testappckan.TestAppCKAN",
    "كانابي_تيستابكان_تيست_اب_CKAN_استدعاء_اكتيون": "ckanapi.testappckan.TestAppCKAN.call_action",
    "كانابي_داتاباكاج_إنشاء_داتاباكاج": "ckanapi.datapackage.create_datapackage",
    "كانابي_داتاباكاج_إنشاء_ريساورك": "ckanapi.datapackage.create_resource",
    "كانابي_داتاباكاج_بوبولات_داتاستور_ريس_فيلدس": "ckanapi.datapackage.populate_datastore_res_fields",
    "كانابي_داتاباكاج_بوبولات_ستشيما_فروم_داتاستور": "ckanapi.datapackage.populate_schema_from_datastore",
    "كانابي_داتاباكاج_داتاسيت_إلى_داتاباكاج": "ckanapi.datapackage.dataset_to_datapackage",
    "كانابي_داتاباكاج_ريساورك_فيلينام": "ckanapi.datapackage.resource_filename",
    "كانابي_ريموتيكان_ريموت_CKAN": "ckanapi.remoteckan.RemoteCKAN",
    "كانابي_ريموتيكان_ريموت_CKAN_أغلق": "ckanapi.remoteckan.RemoteCKAN.close",
    "كانابي_ريموتيكان_ريموت_CKAN_استدعاء_اكتيون": "ckanapi.remoteckan.RemoteCKAN.call_action",
    "كانابي_كلي_احذف_احذف_ثينجس": "ckanapi.cli.delete.delete_things",
    "كانابي_كلي_احذف_احذف_ثينجس_وركير": "ckanapi.cli.delete.delete_things_worker",
    "كانابي_كلي_احذف_يكستراكت_يدس_ور_ناميس": "ckanapi.cli.delete.extract_ids_or_names",
    "كانابي_كلي_اكتيون_اكتيون": "ckanapi.cli.action.action",
    "كانابي_كلي_باتش_باتش_اكتيونس": "ckanapi.cli.batch.batch_actions",
    "كانابي_كلي_باتش_باتش_اكتيونس_وركير": "ckanapi.cli.batch.batch_actions_worker",
    "كانابي_كلي_حمّل_حمّل_ثينجس": "ckanapi.cli.load.load_things",
    "كانابي_كلي_حمّل_حمّل_ثينجس_وركير": "ckanapi.cli.load.load_things_worker",
    "كانابي_كلي_سيرتش_سيرتش_داتاسيتس": "ckanapi.cli.search.search_datasets",
    "كانابي_كلي_فرّغ_بوبولات_ريس_عروض": "ckanapi.cli.dump.populate_res_views",
    "كانابي_كلي_فرّغ_فرّغ_ثينجس": "ckanapi.cli.dump.dump_things",
    "كانابي_كلي_فرّغ_فرّغ_ثينجس_وركير": "ckanapi.cli.dump.dump_things_worker",
    "كانابي_كلي_مين_بارس_ارجومينتس": "ckanapi.cli.main.parse_arguments",
    "كانابي_كلي_مين_مين": "ckanapi.cli.main.main",
    "كانابي_كلي_وتيلس_بريتي_جسون": "ckanapi.cli.utils.pretty_json",
    "كانابي_كلي_وتيلس_كومباكت_جسون": "ckanapi.cli.utils.compact_json",
    "كانابي_كلي_وتيلس_كومبليتيون_إحصاءات": "ckanapi.cli.utils.completion_stats",
    "كانابي_كلي_وتيلس_كويت_صحيح_بيب": "ckanapi.cli.utils.quiet_int_pipe",
    "كانابي_كلي_وركيرس_وركير_بول": "ckanapi.cli.workers.worker_pool",
    "كانابي_كومون_اعكس_ابيكونترولير_اكتيون": "ckanapi.common.reverse_apicontroller_action",
    "كانابي_كومون_اكتيون_شورتكوت": "ckanapi.common.ActionShortcut",
    "كانابي_كومون_بريبار_اكتيون": "ckanapi.common.prepare_action",
    "كانابي_كومون_هل_ملف_ليك": "ckanapi.common.is_file_like",
    "كانابي_لوكالكان_لوكال_CKAN": "ckanapi.localckan.LocalCKAN",
    "كانابي_لوكالكان_لوكال_CKAN_استدعاء_اكتيون": "ckanapi.localckan.LocalCKAN.call_action",
    "كانابي_لوكالكان_لوكال_CKAN_جلب_سيت_وسيرنام": "ckanapi.localckan.LocalCKAN.get_site_username",
    "كانابي_يرورس_CLI_خطأ": "ckanapi.errors.CLIError",
    "كانابي_يرورس_سيرتش_خطأ": "ckanapi.errors.SearchError",
    "كانابي_يرورس_سيرتش_فهرس_خطأ": "ckanapi.errors.SearchIndexError",
    "كانابي_يرورس_سيرتش_كويري_خطأ": "ckanapi.errors.SearchQueryError",
    "كانابي_يرورس_سيرفير_ينكومباتيبل_خطأ": "ckanapi.errors.ServerIncompatibleError",
    "كانابي_يرورس_فاليداتيون_خطأ": "ckanapi.errors.ValidationError",
    "كانابي_يرورس_كانابي_خطأ": "ckanapi.errors.CKANAPIError",
    "كانابي_يرورس_نوت_اوثوريزيد": "ckanapi.errors.NotAuthorized",
    "كانابي_يرورس_نوت_فاوند": "ckanapi.errors.NotFound",
}

CKANAPI_CONSTS = {
    "كانابي_داتاباكاج_DL_CHUNK_SIZE": "ckanapi.datapackage.DL_CHUNK_SIZE",
    "كانابي_ريموتيكان_باراليل_LIMIT": "ckanapi.remoteckan.PARALLEL_LIMIT",
    "كانابي_كلي_سيرتش_ROWS_PER_QUERY": "ckanapi.cli.search.ROWS_PER_QUERY",
    "كانابي_لوكالكان_COPY_CHUNK": "ckanapi.localckan.COPY_CHUNK",
}

IMPORT_MODULES = ['ckanapi', 'ckanapi.cli.action', 'ckanapi.cli.batch', 'ckanapi.cli.delete', 'ckanapi.cli.dump', 'ckanapi.cli.load', 'ckanapi.cli.main', 'ckanapi.cli.search', 'ckanapi.cli.utils', 'ckanapi.cli.workers', 'ckanapi.common', 'ckanapi.datapackage', 'ckanapi.errors', 'ckanapi.localckan', 'ckanapi.remoteckan', 'ckanapi.testappckan']
IMPORT_CHECK = r"(?<![\w.])(?:ckanapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CKANAPI_HELP = [
    "# ckanapi - مكتبة ckanapi للغة APL",
]

_CKANAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ckanapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CKANAPI_CONSTS:
        return CKANAPI_CONSTS[word]
    if word in CKANAPI_FUNCS:
        return CKANAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CKANAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CKANAPI_TOKEN.sub(_ckanapi_replace, text)
