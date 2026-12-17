"""مولّد تلقائياً — مكتبة antimony لـ APL.

مكتبة antimony للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية antimony، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTIMONY_FUNCS = {
    "انتيموني_انتيموني_أضف_افتراضي_ينيتيال_قيم": "antimony.antimony.addDefaultInitialValues",
    "انتيموني_انتيموني_أضف_ديريكتوري": "antimony.antimony.addDirectory",
    "انتيموني_انتيموني_اكتب_SBML_ملف": "antimony.antimony.writeSBMLFile",
    "انتيموني_انتيموني_اكتب_انتيموني_ملف": "antimony.antimony.writeAntimonyFile",
    "انتيموني_انتيموني_اكتب_كومب_SBML_ملف": "antimony.antimony.writeCompSBMLFile",
    "انتيموني_انتيموني_امسح_بريفياوس_لودس": "antimony.antimony.clearPreviousLoads",
    "انتيموني_انتيموني_امسح_ديريكتوريس": "antimony.antimony.clearDirectories",
    "انتيموني_انتيموني_برينت_كل_بيانات_فور": "antimony.antimony.printAllDataFor",
    "انتيموني_انتيموني_تشيك_مودول": "antimony.antimony.checkModule",
    "انتيموني_انتيموني_جلب_SBML_معلومات_ميساجيس": "antimony.antimony.getSBMLInfoMessages",
    "انتيموني_انتيموني_جلب_SBML_نص": "antimony.antimony.getSBMLString",
    "انتيموني_انتيموني_جلب_SBML_وارنينجس": "antimony.antimony.getSBMLWarnings",
    "انتيموني_انتيموني_جلب_T_0_فور_يفينت": "antimony.antimony.getT0ForEvent",
    "انتيموني_انتيموني_جلب_آخر_خطأ": "antimony.antimony.getLastError",
    "انتيموني_انتيموني_جلب_الترتيب_اسيجنمينت_فاريابل_فور_يفينت": "antimony.antimony.getNthAssignmentVariableForEvent",
    "انتيموني_انتيموني_جلب_الترتيب_اسيجنمينت_يكواتيون_فور_يفينت": "antimony.antimony.getNthAssignmentEquationForEvent",
    "انتيموني_انتيموني_جلب_الترتيب_ريبلاسيمينت_سيمبول_اسم": "antimony.antimony.getNthReplacementSymbolName",
    "انتيموني_انتيموني_جلب_الترتيب_ريبلاسيمينت_سيمبول_اسم_بيتوين": "antimony.antimony.getNthReplacementSymbolNameBetween",
    "انتيموني_انتيموني_جلب_الترتيب_ريبلاسيمينت_سيمبول_زوج": "antimony.antimony.getNthReplacementSymbolPair",
    "انتيموني_انتيموني_جلب_الترتيب_ريبلاسيمينت_سيمبول_زوج_بيتوين": "antimony.antimony.getNthReplacementSymbolPairBetween",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_اسم": "antimony.antimony.getNthReactionName",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_ريكتانت_ستويتشيوميتريس": "antimony.antimony.getNthReactionReactantStoichiometries",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_ريكتانت_ناميس": "antimony.antimony.getNthReactionReactantNames",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_ضرب_ستويتشيوميتريس": "antimony.antimony.getNthReactionProductStoichiometries",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_ضرب_ناميس": "antimony.antimony.getNthReactionProductNames",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_مث_ريكتانت_اسم": "antimony.antimony.getNthReactionMthReactantName",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_مث_ريكتانت_ستويتشيوميتريس": "antimony.antimony.getNthReactionMthReactantStoichiometries",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_مث_ضرب_اسم": "antimony.antimony.getNthReactionMthProductName",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_مث_ضرب_ستويتشيوميتريس": "antimony.antimony.getNthReactionMthProductStoichiometries",
    "انتيموني_انتيموني_جلب_الترتيب_ريكتيون_معدل": "antimony.antimony.getNthReactionRate",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_اسم_من_نوع": "antimony.antimony.getNthSymbolNameOfType",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_اسم_ين_ينتيرفاك_من": "antimony.antimony.getNthSymbolNameInInterfaceOf",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_اسيجنمينت_رول_من_نوع": "antimony.antimony.getNthSymbolAssignmentRuleOfType",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_ديسبلي_اسم_من_نوع": "antimony.antimony.getNthSymbolDisplayNameOfType",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_كومبارتمينت_من_نوع": "antimony.antimony.getNthSymbolCompartmentOfType",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_معدل_رول_من_نوع": "antimony.antimony.getNthSymbolRateRuleOfType",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_يكواتيون_من_نوع": "antimony.antimony.getNthSymbolEquationOfType",
    "انتيموني_انتيموني_جلب_الترتيب_سيمبول_ينيتيال_اسيجنمينت_من_نوع": "antimony.antimony.getNthSymbolInitialAssignmentOfType",
    "انتيموني_انتيموني_جلب_الترتيب_فورمير_سيمبول_اسم": "antimony.antimony.getNthFormerSymbolName",
    "انتيموني_انتيموني_جلب_الترتيب_فورمير_سيمبول_اسم_بيتوين": "antimony.antimony.getNthFormerSymbolNameBetween",
    "انتيموني_انتيموني_جلب_الترتيب_مودول_اسم": "antimony.antimony.getNthModuleName",
    "انتيموني_انتيموني_جلب_الترتيب_وسير_فونكتيون_ارجومينتس": "antimony.antimony.getNthUserFunctionArguments",
    "انتيموني_انتيموني_جلب_الترتيب_وسير_فونكتيون_اسم": "antimony.antimony.getNthUserFunctionName",
    "انتيموني_انتيموني_جلب_الترتيب_وسير_فونكتيون_بودي": "antimony.antimony.getNthUserFunctionBody",
    "انتيموني_انتيموني_جلب_الترتيب_وسير_فونكتيون_مث_ارجومينت": "antimony.antimony.getNthUserFunctionMthArgument",
    "انتيموني_انتيموني_جلب_الترتيب_يفينت_اسم": "antimony.antimony.getNthEventName",
    "انتيموني_انتيموني_جلب_الترتيب_ينتيراكتيون_ديفيدير": "antimony.antimony.getNthInteractionDivider",
    "انتيموني_انتيموني_جلب_الترتيب_ينتيراكتيون_مث_ينتيراكتور_اسم": "antimony.antimony.getNthInteractionMthInteractorName",
    "انتيموني_انتيموني_جلب_الترتيب_ينتيراكتيون_مث_ينتيراكتي_اسم": "antimony.antimony.getNthInteractionMthInteracteeName",
    "انتيموني_انتيموني_جلب_الترتيب_ينتيراكتيون_ينتيراكتور_ناميس": "antimony.antimony.getNthInteractionInteractorNames",
    "انتيموني_انتيموني_جلب_الترتيب_ينتيراكتيون_ينتيراكتي_ناميس": "antimony.antimony.getNthInteractionInteracteeNames",
    "انتيموني_انتيموني_جلب_انتيموني_نص": "antimony.antimony.getAntimonyString",
    "انتيموني_انتيموني_جلب_بريوريتي_فور_يفينت": "antimony.antimony.getPriorityForEvent",
    "انتيموني_انتيموني_جلب_بيرسيستينك_فور_يفينت": "antimony.antimony.getPersistenceForEvent",
    "انتيموني_انتيموني_جلب_تأخير_فور_يفينت": "antimony.antimony.getDelayForEvent",
    "انتيموني_انتيموني_جلب_تريجير_فور_يفينت": "antimony.antimony.getTriggerForEvent",
    "انتيموني_انتيموني_جلب_ريكتانت_ستويتشيوميتريس": "antimony.antimony.getReactantStoichiometries",
    "انتيموني_انتيموني_جلب_ريكتانت_ناميس": "antimony.antimony.getReactantNames",
    "انتيموني_انتيموني_جلب_ريكتيون_راتيس": "antimony.antimony.getReactionRates",
    "انتيموني_انتيموني_جلب_ريكتيون_ناميس": "antimony.antimony.getReactionNames",
    "انتيموني_انتيموني_جلب_سيمبول_اسيجنمينت_روليس_من_نوع": "antimony.antimony.getSymbolAssignmentRulesOfType",
    "انتيموني_انتيموني_جلب_سيمبول_ديسبلي_ناميس_من_نوع": "antimony.antimony.getSymbolDisplayNamesOfType",
    "انتيموني_انتيموني_جلب_سيمبول_سوبستانك_فقط": "antimony.antimony.getSymbolSubstanceOnly",
    "انتيموني_انتيموني_جلب_سيمبول_كومبارتمينتس_من_نوع": "antimony.antimony.getSymbolCompartmentsOfType",
    "انتيموني_انتيموني_جلب_سيمبول_معدل_روليس_من_نوع": "antimony.antimony.getSymbolRateRulesOfType",
    "انتيموني_انتيموني_جلب_سيمبول_ناميس_من_نوع": "antimony.antimony.getSymbolNamesOfType",
    "انتيموني_انتيموني_جلب_سيمبول_ناميس_ين_ينتيرفاك_من": "antimony.antimony.getSymbolNamesInInterfaceOf",
    "انتيموني_انتيموني_جلب_سيمبول_يكواتيونس_من_نوع": "antimony.antimony.getSymbolEquationsOfType",
    "انتيموني_انتيموني_جلب_سيمبول_يملك_قيمة": "antimony.antimony.getSymbolHasValue",
    "انتيموني_انتيموني_جلب_سيمبول_ينيتيال_اسيجنمينتس_من_نوع": "antimony.antimony.getSymbolInitialAssignmentsOfType",
    "انتيموني_انتيموني_جلب_ضرب_ستويتشيوميتريس": "antimony.antimony.getProductStoichiometries",
    "انتيموني_انتيموني_جلب_ضرب_ناميس": "antimony.antimony.getProductNames",
    "انتيموني_انتيموني_جلب_فروم_تريجير_فور_يفينت": "antimony.antimony.getFromTriggerForEvent",
    "انتيموني_انتيموني_جلب_فيرسيون_نص": "antimony.antimony.getVersionStr",
    "انتيموني_انتيموني_جلب_كل_ريبلاسيمينت_سيمبول_أزواج": "antimony.antimony.getAllReplacementSymbolPairs",
    "انتيموني_انتيموني_جلب_كل_ريبلاسيمينت_سيمبول_أزواج_بيتوين": "antimony.antimony.getAllReplacementSymbolPairsBetween",
    "انتيموني_انتيموني_جلب_كومب_SBML_نص": "antimony.antimony.getCompSBMLString",
    "انتيموني_انتيموني_جلب_كومبارتمينت_فور_سيمبول": "antimony.antimony.getCompartmentForSymbol",
    "انتيموني_انتيموني_جلب_مودول_ناميس": "antimony.antimony.getModuleNames",
    "انتيموني_انتيموني_جلب_مين_مودول_اسم": "antimony.antimony.getMainModuleName",
    "انتيموني_انتيموني_جلب_نوع_من_سيمبول": "antimony.antimony.getTypeOfSymbol",
    "انتيموني_انتيموني_جلب_نوع_من_يكواتيون_فور_سيمبول": "antimony.antimony.getTypeOfEquationForSymbol",
    "انتيموني_انتيموني_جلب_نوم_اسيجنمينتس_فور_يفينت": "antimony.antimony.getNumAssignmentsForEvent",
    "انتيموني_انتيموني_جلب_نوم_برودوكتس": "antimony.antimony.getNumProducts",
    "انتيموني_انتيموني_جلب_نوم_ريبلاسيد_سيمبول_ناميس": "antimony.antimony.getNumReplacedSymbolNames",
    "انتيموني_انتيموني_جلب_نوم_ريبلاسيد_سيمبول_ناميس_بيتوين": "antimony.antimony.getNumReplacedSymbolNamesBetween",
    "انتيموني_انتيموني_جلب_نوم_ريكتانتس": "antimony.antimony.getNumReactants",
    "انتيموني_انتيموني_جلب_نوم_ريكتيون_راتيس": "antimony.antimony.getNumReactionRates",
    "انتيموني_انتيموني_جلب_نوم_ريكتيونس": "antimony.antimony.getNumReactions",
    "انتيموني_انتيموني_جلب_نوم_سيمبولس_من_نوع": "antimony.antimony.getNumSymbolsOfType",
    "انتيموني_انتيموني_جلب_نوم_سيمبولس_ين_ينتيرفاك_من": "antimony.antimony.getNumSymbolsInInterfaceOf",
    "انتيموني_انتيموني_جلب_نوم_فيليس": "antimony.antimony.getNumFiles",
    "انتيموني_انتيموني_جلب_نوم_مودوليس": "antimony.antimony.getNumModules",
    "انتيموني_انتيموني_جلب_نوم_وسير_فونكتيون_ارجومينتس": "antimony.antimony.getNumUserFunctionArguments",
    "انتيموني_انتيموني_جلب_نوم_وسير_فونكتيونس": "antimony.antimony.getNumUserFunctions",
    "انتيموني_انتيموني_جلب_نوم_يفينتس": "antimony.antimony.getNumEvents",
    "انتيموني_انتيموني_جلب_نوم_ينتيراكتورس": "antimony.antimony.getNumInteractors",
    "انتيموني_انتيموني_جلب_نوم_ينتيراكتيس": "antimony.antimony.getNumInteractees",
    "انتيموني_انتيموني_جلب_نوم_ينتيراكتيونس": "antimony.antimony.getNumInteractions",
    "انتيموني_انتيموني_جلب_وارنينجس": "antimony.antimony.getWarnings",
    "انتيموني_انتيموني_جلب_يفينت_ناميس": "antimony.antimony.getEventNames",
    "انتيموني_انتيموني_جلب_يفينت_يملك_بريوريتي": "antimony.antimony.getEventHasPriority",
    "انتيموني_انتيموني_جلب_يفينت_يملك_تأخير": "antimony.antimony.getEventHasDelay",
    "انتيموني_انتيموني_جلب_ينتيراكتور_ناميس": "antimony.antimony.getInteractorNames",
    "انتيموني_انتيموني_جلب_ينتيراكتي_ناميس": "antimony.antimony.getInteracteeNames",
    "انتيموني_انتيموني_جلب_ينتيراكتيون_ديفيديرس": "antimony.antimony.getInteractionDividers",
    "انتيموني_انتيموني_حمّل_SBML_ملف": "antimony.antimony.loadSBMLFile",
    "انتيموني_انتيموني_حمّل_SBML_نص": "antimony.antimony.loadSBMLString",
    "انتيموني_انتيموني_حمّل_SBML_نص_ويث_لوكاتيون": "antimony.antimony.loadSBMLStringWithLocation",
    "انتيموني_انتيموني_حمّل_انتيموني_ملف": "antimony.antimony.loadAntimonyFile",
    "انتيموني_انتيموني_حمّل_انتيموني_نص": "antimony.antimony.loadAntimonyString",
    "انتيموني_انتيموني_حمّل_ملف": "antimony.antimony.loadFile",
    "انتيموني_انتيموني_حمّل_نص": "antimony.antimony.loadString",
    "انتيموني_انتيموني_ريفيرت_إلى": "antimony.antimony.revertTo",
    "انتيموني_انتيموني_ضبط_احذف_فونكتيون_ديفينيتيونس": "antimony.antimony.setRemoveFunctionDefinitions",
    "انتيموني_انتيموني_ضبط_اكتب_SBML_تيميستامب": "antimony.antimony.setWriteSBMLTimestamp",
    "انتيموني_انتيموني_ضبط_بار_أرقام_ار_ديمينسيونليس": "antimony.antimony.setBareNumbersAreDimensionless",
    "انتيموني_انتيموني_فري_كل": "antimony.antimony.freeAll",
}

ANTIMONY_CONSTS = {
}

IMPORT_MODULES = ['antimony', 'antimony.antimony']
IMPORT_CHECK = r"(?<![\w.])(?:antimony)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTIMONY_HELP = [
    "# antimony - مكتبة antimony للغة APL",
]

_ANTIMONY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _antimony_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTIMONY_CONSTS:
        return ANTIMONY_CONSTS[word]
    if word in ANTIMONY_FUNCS:
        return ANTIMONY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTIMONY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTIMONY_TOKEN.sub(_antimony_replace, text)
