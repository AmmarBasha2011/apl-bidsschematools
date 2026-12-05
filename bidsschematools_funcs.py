"""مولّد تلقائياً — مكتبة bidsschematools لـ APL.

مكتبة bidsschematools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bidsschematools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIDSSCHEMATOOLS_FUNCS = {
    "بيدستشيماتولس_أنواع_بروتوكولس_M_0_سكان": "bidsschematools.types.protocols.M0scan",
    "بيدستشيماتولس_أنواع_بروتوكولس_اتلاس_ديسكريبتيون": "bidsschematools.types.protocols.AtlasDescription",
    "بيدستشيماتولس_أنواع_بروتوكولس_اسلكونتيكست": "bidsschematools.types.protocols.Aslcontext",
    "بيدستشيماتولس_أنواع_بروتوكولس_اسوسياتيونس": "bidsschematools.types.protocols.Associations",
    "بيدستشيماتولس_أنواع_بروتوكولس_بفال": "bidsschematools.types.protocols.Bval",
    "بيدستشيماتولس_أنواع_بروتوكولس_بفيك": "bidsschematools.types.protocols.Bvec",
    "بيدستشيماتولس_أنواع_بروتوكولس_تشانيلس": "bidsschematools.types.protocols.Channels",
    "بيدستشيماتولس_أنواع_بروتوكولس_تيف": "bidsschematools.types.protocols.Tiff",
    "بيدستشيماتولس_أنواع_بروتوكولس_جزيب": "bidsschematools.types.protocols.Gzip",
    "بيدستشيماتولس_أنواع_بروتوكولس_داتاسيت": "bidsschematools.types.protocols.Dataset",
    "بيدستشيماتولس_أنواع_بروتوكولس_ديم_معلومات": "bidsschematools.types.protocols.DimInfo",
    "بيدستشيماتولس_أنواع_بروتوكولس_سوبجيكت": "bidsschematools.types.protocols.Subject",
    "بيدستشيماتولس_أنواع_بروتوكولس_سوبجيكتس": "bidsschematools.types.protocols.Subjects",
    "بيدستشيماتولس_أنواع_بروتوكولس_سيسيونس": "bidsschematools.types.protocols.Sessions",
    "بيدستشيماتولس_أنواع_بروتوكولس_فيسيو": "bidsschematools.types.protocols.Physio",
    "بيدستشيماتولس_أنواع_بروتوكولس_كسيزت_ونيتس": "bidsschematools.types.protocols.XyztUnits",
    "بيدستشيماتولس_أنواع_بروتوكولس_كوردسيستيم": "bidsschematools.types.protocols.Coordsystem",
    "بيدستشيماتولس_أنواع_بروتوكولس_كوردسيستيمس": "bidsschematools.types.protocols.Coordsystems",
    "بيدستشيماتولس_أنواع_بروتوكولس_كونتيكست": "bidsschematools.types.protocols.Context",
    "بيدستشيماتولس_أنواع_بروتوكولس_ماجنيتود": "bidsschematools.types.protocols.Magnitude",
    "بيدستشيماتولس_أنواع_بروتوكولس_ماجنيتود_1": "bidsschematools.types.protocols.Magnitude1",
    "بيدستشيماتولس_أنواع_بروتوكولس_نيفتي_هيدير": "bidsschematools.types.protocols.NiftiHeader",
    "بيدستشيماتولس_أنواع_بروتوكولس_وم": "bidsschematools.types.protocols.Ome",
    "بيدستشيماتولس_أنواع_بروتوكولس_يفينتس": "bidsschematools.types.protocols.Events",
    "بيدستشيماتولس_أنواع_بروتوكولس_يليكتروديس": "bidsschematools.types.protocols.Electrodes",
    "بيدستشيماتولس_أنواع_كونتيكست_M_0_سكان": "bidsschematools.types.context.M0scan",
    "بيدستشيماتولس_أنواع_كونتيكست_اتلاس_ديسكريبتيون": "bidsschematools.types.context.AtlasDescription",
    "بيدستشيماتولس_أنواع_كونتيكست_اسلكونتيكست": "bidsschematools.types.context.Aslcontext",
    "بيدستشيماتولس_أنواع_كونتيكست_اسوسياتيونس": "bidsschematools.types.context.Associations",
    "بيدستشيماتولس_أنواع_كونتيكست_بفال": "bidsschematools.types.context.Bval",
    "بيدستشيماتولس_أنواع_كونتيكست_بفيك": "bidsschematools.types.context.Bvec",
    "بيدستشيماتولس_أنواع_كونتيكست_تشانيلس": "bidsschematools.types.context.Channels",
    "بيدستشيماتولس_أنواع_كونتيكست_تيف": "bidsschematools.types.context.Tiff",
    "بيدستشيماتولس_أنواع_كونتيكست_جزيب": "bidsschematools.types.context.Gzip",
    "بيدستشيماتولس_أنواع_كونتيكست_داتاسيت": "bidsschematools.types.context.Dataset",
    "بيدستشيماتولس_أنواع_كونتيكست_ديم_معلومات": "bidsschematools.types.context.DimInfo",
    "بيدستشيماتولس_أنواع_كونتيكست_سوبجيكت": "bidsschematools.types.context.Subject",
    "بيدستشيماتولس_أنواع_كونتيكست_سوبجيكتس": "bidsschematools.types.context.Subjects",
    "بيدستشيماتولس_أنواع_كونتيكست_سيسيونس": "bidsschematools.types.context.Sessions",
    "بيدستشيماتولس_أنواع_كونتيكست_فيسيو": "bidsschematools.types.context.Physio",
    "بيدستشيماتولس_أنواع_كونتيكست_كسيزت_ونيتس": "bidsschematools.types.context.XyztUnits",
    "بيدستشيماتولس_أنواع_كونتيكست_كوردسيستيم": "bidsschematools.types.context.Coordsystem",
    "بيدستشيماتولس_أنواع_كونتيكست_كوردسيستيمس": "bidsschematools.types.context.Coordsystems",
    "بيدستشيماتولس_أنواع_كونتيكست_كونتيكست": "bidsschematools.types.context.Context",
    "بيدستشيماتولس_أنواع_كونتيكست_ماجنيتود": "bidsschematools.types.context.Magnitude",
    "بيدستشيماتولس_أنواع_كونتيكست_ماجنيتود_1": "bidsschematools.types.context.Magnitude1",
    "بيدستشيماتولس_أنواع_كونتيكست_نيفتي_هيدير": "bidsschematools.types.context.NiftiHeader",
    "بيدستشيماتولس_أنواع_كونتيكست_وم": "bidsschematools.types.context.Ome",
    "بيدستشيماتولس_أنواع_كونتيكست_يفينتس": "bidsschematools.types.context.Events",
    "بيدستشيماتولس_أنواع_كونتيكست_يليكتروديس": "bidsschematools.types.context.Electrodes",
    "بيدستشيماتولس_أنواع_ناميسباك_مابينج_ينكودير": "bidsschematools.types.namespace.MappingEncoder",
    "بيدستشيماتولس_أنواع_ناميسباك_مابينج_ينكودير_افتراضي": "bidsschematools.types.namespace.MappingEncoder.default",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك": "bidsschematools.types.namespace.Namespace",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_إلى_جسون": "bidsschematools.types.namespace.Namespace.to_json",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_إلى_قاموس": "bidsschematools.types.namespace.Namespace.to_dict",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_بويلد": "bidsschematools.types.namespace.Namespace.build",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_عرض": "bidsschematools.types.namespace.Namespace.view",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_عناصر": "bidsschematools.types.namespace.Namespace.items",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_فروم_جسون": "bidsschematools.types.namespace.Namespace.from_json",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_فروم_ديريكتوري": "bidsschematools.types.namespace.Namespace.from_directory",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_قيم": "bidsschematools.types.namespace.Namespace.values",
    "بيدستشيماتولس_أنواع_ناميسباك_ناميسباك_مفاتيح": "bidsschematools.types.namespace.Namespace.keys",
    "بيدستشيماتولس_أنواع_ناميسباك_نس_عناصر_عرض": "bidsschematools.types.namespace.NsItemsView",
    "بيدستشيماتولس_أنواع_ناميسباك_نس_قيم_عرض": "bidsschematools.types.namespace.NsValuesView",
    "بيدستشيماتولس_أنواع_ناميسباك_نس_مفاتيح_عرض": "bidsschematools.types.namespace.NsKeysView",
    "بيدستشيماتولس_أنواع_ناميسباك_يكسباند": "bidsschematools.types.namespace.expand",
    "بيدستشيماتولس_روليس_ريجيكسيفي_فيلينام_روليس": "bidsschematools.rules.regexify_filename_rules",
    "بيدستشيماتولس_ريندير_تابليس_ماك_جسون_تابل": "bidsschematools.render.tables.make_json_table",
    "بيدستشيماتولس_ريندير_تابليس_ماك_سوبوبجيكت_تابل": "bidsschematools.render.tables.make_subobject_table",
    "بيدستشيماتولس_ريندير_تابليس_ماك_سوفيكس_تابل": "bidsschematools.render.tables.make_suffix_table",
    "بيدستشيماتولس_ريندير_تابليس_ماك_سيديكار_تابل": "bidsschematools.render.tables.make_sidecar_table",
    "بيدستشيماتولس_ريندير_تابليس_ماك_كولومنس_تابل": "bidsschematools.render.tables.make_columns_table",
    "بيدستشيماتولس_ريندير_تابليس_ماك_ميتاداتا_تابل": "bidsschematools.render.tables.make_metadata_table",
    "بيدستشيماتولس_ريندير_تابليس_ماك_ينتيتي_تابل": "bidsschematools.render.tables.make_entity_table",
    "بيدستشيماتولس_ريندير_تسف_فينك": "bidsschematools.render.tsv.fence",
    "بيدستشيماتولس_ريندير_نص_ألحق_فيلينام_تيمبلات_ليجيند": "bidsschematools.render.text.append_filename_template_legend",
    "بيدستشيماتولس_ريندير_نص_ديفين_الويد_توب_ديريكتوريس": "bidsschematools.render.text.define_allowed_top_directories",
    "بيدستشيماتولس_ريندير_نص_ديفين_كومون_برينسيبليس": "bidsschematools.render.text.define_common_principles",
    "بيدستشيماتولس_ريندير_نص_ريندير_نص": "bidsschematools.render.text.render_text",
    "بيدستشيماتولس_ريندير_نص_قيمة_مفتاح_تابل": "bidsschematools.render.text.value_key_table",
    "بيدستشيماتولس_ريندير_نص_ماك_جلوساري": "bidsschematools.render.text.make_glossary",
    "بيدستشيماتولس_ريندير_نص_ماك_فيلينام_تيمبلات": "bidsschematools.render.text.make_filename_template",
    "بيدستشيماتولس_ريندير_نص_ماك_ينتيتي_ديفينيتيونس": "bidsschematools.render.text.make_entity_definitions",
    "بيدستشيماتولس_ريندير_وتيلس_أسقط_ونوسيد_ينتيتيس": "bidsschematools.render.utils.drop_unused_entities",
    "بيدستشيماتولس_ريندير_وتيلس_بروباجات_فينك_استثناء": "bidsschematools.render.utils.propagate_fence_exception",
    "بيدستشيماتولس_ريندير_وتيلس_جلب_ريلباث": "bidsschematools.render.utils.get_relpath",
    "بيدستشيماتولس_ريندير_وتيلس_جلب_لينك": "bidsschematools.render.utils.get_link",
    "بيدستشيماتولس_ريندير_وتيلس_ديسكريب_فاليد_قيم": "bidsschematools.render.utils.describe_valid_values",
    "بيدستشيماتولس_ريندير_وتيلس_ريسولف_ميتاداتا_نوع": "bidsschematools.render.utils.resolve_metadata_type",
    "بيدستشيماتولس_ريندير_وتيلس_سطّح_مولتينديكسيد_كولومنس": "bidsschematools.render.utils.flatten_multiindexed_columns",
    "بيدستشيماتولس_ريندير_وتيلس_كومبين_يكستينسيونس": "bidsschematools.render.utils.combine_extensions",
    "بيدستشيماتولس_ريندير_وتيلس_نورماليز_بريكس": "bidsschematools.render.utils.normalize_breaks",
    "بيدستشيماتولس_ريندير_وتيلس_نورماليز_ريكويريمينتس": "bidsschematools.render.utils.normalize_requirements",
    "بيدستشيماتولس_ريندير_وتيلس_نوم_2_كلمات": "bidsschematools.render.utils.num2words",
    "بيدستشيماتولس_ستشيما_BIDS_ستشيما_خطأ": "bidsschematools.schema.BIDSSchemaError",
    "بيدستشيماتولس_ستشيما_ديريفيرينك": "bidsschematools.schema.dereference",
    "بيدستشيماتولس_ستشيما_سطّح_ينومس": "bidsschematools.schema.flatten_enums",
    "بيدستشيماتولس_ستشيما_صفّي_ستشيما": "bidsschematools.schema.filter_schema",
    "بيدستشيماتولس_ستشيما_فاليدات_ستشيما": "bidsschematools.schema.validate_schema",
    "بيدستشيماتولس_ستشيما_يكسبورت_ستشيما": "bidsschematools.schema.export_schema",
    "بيدستشيماتولس_فاليداتور_اكتب_ريبورت": "bidsschematools.validator.write_report",
    "بيدستشيماتولس_فاليداتور_سجل_يرورس": "bidsschematools.validator.log_errors",
    "بيدستشيماتولس_فاليداتور_سيليكت_ستشيما_مسار": "bidsschematools.validator.select_schema_path",
    "بيدستشيماتولس_فاليداتور_فاليدات_بيدس": "bidsschematools.validator.validate_bids",
    "بيدستشيماتولس_فاليداتور_فاليدات_كل": "bidsschematools.validator.validate_all",
    "بيدستشيماتولس_وتيلس_جسونستشيما_فاليداتور": "bidsschematools.utils.jsonschema_validator",
    "بيدستشيماتولس_وتيلس_جلب_بوندليد_ستشيما_مسار": "bidsschematools.utils.get_bundled_schema_path",
    "بيدستشيماتولس_وتيلس_جلب_لوجير": "bidsschematools.utils.get_logger",
    "بيدستشيماتولس_وتيلس_ضبط_لوجير_ليفيل": "bidsschematools.utils.set_logger_level",
    "بيدستشيماتولس_وتيلس_كونفيجور_لوجير": "bidsschematools.utils.configure_logger",
    "بيدستشيماتولس_وتيلس_وارنينجس_صفّي": "bidsschematools.utils.WarningsFilter",
    "بيدستشيماتولس_وتيلس_ين_كونتيكست": "bidsschematools.utils.in_context",
    "بيدستشيماتولس_يكسبريسيونس_AST_نود": "bidsschematools.expressions.ASTNode",
    "بيدستشيماتولس_يكسبريسيونس_اتوميز": "bidsschematools.expressions.atomize",
    "بيدستشيماتولس_يكسبريسيونس_اري": "bidsschematools.expressions.Array",
    "بيدستشيماتولس_يكسبريسيونس_بارس": "bidsschematools.expressions.parse",
    "بيدستشيماتولس_يكسبريسيونس_بروبيرتي": "bidsschematools.expressions.Property",
    "بيدستشيماتولس_يكسبريسيونس_بين_وب": "bidsschematools.expressions.BinOp",
    "بيدستشيماتولس_يكسبريسيونس_بين_وب_ميب": "bidsschematools.expressions.BinOp.maybe",
    "بيدستشيماتولس_يكسبريسيونس_فونكتيون": "bidsschematools.expressions.Function",
    "بيدستشيماتولس_يكسبريسيونس_وبجيكت": "bidsschematools.expressions.Object",
    "بيدستشيماتولس_يكسبريسيونس_يليمينت": "bidsschematools.expressions.Element",
    "بيدستشيماتولس_يكسبريسيونس_يمين_وب": "bidsschematools.expressions.RightOp",
    "بيدستشيماتولس_يكسبريسيونس_يمين_وب_ميب": "bidsschematools.expressions.RightOp.maybe",
}

BIDSSCHEMATOOLS_CONSTS = {
    "بيدستشيماتولس_أنواع_كونتيكست_TYPE_تشيكينج": "bidsschematools.types.context.TYPE_CHECKING",
    "بيدستشيماتولس_ريندير_تابليس_جلوساري_PATH": "bidsschematools.render.tables.GLOSSARY_PATH",
    "بيدستشيماتولس_ريندير_تابليس_ينتيتيس_PATH": "bidsschematools.render.tables.ENTITIES_PATH",
    "بيدستشيماتولس_ريندير_نص_جلوساري_PATH": "bidsschematools.render.text.GLOSSARY_PATH",
    "بيدستشيماتولس_ريندير_نص_ينتيتيس_PATH": "bidsschematools.render.text.ENTITIES_PATH",
    "بيدستشيماتولس_فاليداتور_فاليداتور_ستشيما_كومباتيبيليتي_LEVEL": "bidsschematools.validator.VALIDATOR_SCHEMA_COMPATIBILITY_LEVEL",
}

IMPORT_MODULES = ['bidsschematools', 'bidsschematools.expressions', 'bidsschematools.render.tables', 'bidsschematools.render.text', 'bidsschematools.render.tsv', 'bidsschematools.render.utils', 'bidsschematools.rules', 'bidsschematools.schema', 'bidsschematools.types.context', 'bidsschematools.types.namespace', 'bidsschematools.types.protocols', 'bidsschematools.utils', 'bidsschematools.validator']
IMPORT_CHECK = r"(?<![\w.])(?:bidsschematools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIDSSCHEMATOOLS_HELP = [
    "# bidsschematools - مكتبة bidsschematools للغة APL",
]

_BIDSSCHEMATOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bidsschematools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIDSSCHEMATOOLS_CONSTS:
        return BIDSSCHEMATOOLS_CONSTS[word]
    if word in BIDSSCHEMATOOLS_FUNCS:
        return BIDSSCHEMATOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIDSSCHEMATOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIDSSCHEMATOOLS_TOKEN.sub(_bidsschematools_replace, text)
