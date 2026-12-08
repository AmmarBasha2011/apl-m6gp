"""مولّد تلقائياً — مكتبة m6gp لـ APL.

مكتبة m6gp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية m6gp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

M6GP_FUNCS = {
    "م_6_جب_جينيتيك_وبيراتورس_M5ADD": "m6gp.GeneticOperators.M5ADD",
    "م_6_جب_جينيتيك_وبيراتورس_M5REM": "m6gp.GeneticOperators.M5REM",
    "م_6_جب_جينيتيك_وبيراتورس_M5XO": "m6gp.GeneticOperators.M5XO",
    "م_6_جب_جينيتيك_وبيراتورس_STMUT": "m6gp.GeneticOperators.STMUT",
    "م_6_جب_جينيتيك_وبيراتورس_STXO": "m6gp.GeneticOperators.STXO",
    "م_6_جب_جينيتيك_وبيراتورس_تاورنامينت": "m6gp.GeneticOperators.tournament",
    "م_6_جب_جينيتيك_وبيراتورس_تجاهل_ينديفيدوال_ويث_ينفاليد_حجم": "m6gp.GeneticOperators.discardIndividualWithInvalidSize",
    "م_6_جب_جينيتيك_وبيراتورس_جلب_باريتو_فرونتير": "m6gp.GeneticOperators.getParetoFrontier",
    "م_6_جب_جينيتيك_وبيراتورس_جلب_وفسبرينج": "m6gp.GeneticOperators.getOffspring",
    "م_6_جب_جينيتيك_وبيراتورس_داوبل_تاورنامينت": "m6gp.GeneticOperators.doubleTournament",
    "م_6_جب_جينيتيك_وبيراتورس_قسّم_ينتو_فرونتيرس": "m6gp.GeneticOperators.splitIntoFrontiers",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_جلب_ينفيرس_كوفاريانك_ماتريكس": "m6gp.MahalanobisDistanceClassifier.getInverseCovarianceMatrix",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_ماهالانوبيس_ديستانك": "m6gp.MahalanobisDistanceClassifier.mahalanobisDistance",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_ماهالانوبيس_ديستانك_كلاسيفير": "m6gp.MahalanobisDistanceClassifier.MahalanobisDistanceClassifier",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_ماهالانوبيس_ديستانك_كلاسيفير_بريديكت": "m6gp.MahalanobisDistanceClassifier.MahalanobisDistanceClassifier.predict",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_ماهالانوبيس_ديستانك_كلاسيفير_فيت": "m6gp.MahalanobisDistanceClassifier.MahalanobisDistanceClassifier.fit",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_ينفيرس_ماتريكس": "m6gp.MahalanobisDistanceClassifier.inverseMatrix",
    "م_6_جب_ماهالانوبيس_ديستانك_كلاسيفير_يوكليدين_ديستانك": "m6gp.MahalanobisDistanceClassifier.euclideanDistance",
    "م_6_جب_نود_نود": "m6gp.Node.Node",
    "م_6_جب_نود_نود_إنشاء": "m6gp.Node.Node.create",
    "م_6_جب_نود_نود_انسخ": "m6gp.Node.Node.copy",
    "م_6_جب_نود_نود_برون": "m6gp.Node.Node.prun",
    "م_6_جب_نود_نود_جلب_حجم": "m6gp.Node.Node.getSize",
    "م_6_جب_نود_نود_جلب_ديبث": "m6gp.Node.Node.getDepth",
    "م_6_جب_نود_نود_جلب_سيمانتيكس": "m6gp.Node.Node.getSemantics",
    "م_6_جب_نود_نود_جلب_عشوائي_نود": "m6gp.Node.Node.getRandomNode",
    "م_6_جب_نود_نود_ريديريكت": "m6gp.Node.Node.redirect",
    "م_6_جب_نود_نود_سواب": "m6gp.Node.Node.swap",
    "م_6_جب_نود_نود_كالكولات": "m6gp.Node.Node.calculate",
    "م_6_جب_نود_نود_كلون": "m6gp.Node.Node.clone",
    "م_6_جب_نود_نود_هل_ليف": "m6gp.Node.Node.isLeaf",
    "م_6_جب_ينديفيدوال_ينديفيدوال": "m6gp.Individual.Individual",
    "م_6_جب_ينديفيدوال_ينديفيدوال_إنشاء": "m6gp.Individual.Individual.create",
    "م_6_جب_ينديفيدوال_ينديفيدوال_إنشاء_موديل": "m6gp.Individual.Individual.createModel",
    "م_6_جب_ينديفيدوال_ينديفيدوال_انسخ": "m6gp.Individual.Individual.copy",
    "م_6_جب_ينديفيدوال_ينديفيدوال_برون": "m6gp.Individual.Individual.prun",
    "م_6_جب_ينديفيدوال_ينديفيدوال_بريديكت": "m6gp.Individual.Individual.predict",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_MSE": "m6gp.Individual.Individual.getMSE",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_اكوراسي": "m6gp.Individual.Individual.getAccuracy",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_ترينينج_بريديكتيونس": "m6gp.Individual.Individual.getTrainingPredictions",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_ترينينج_ميسور": "m6gp.Individual.Individual.getTrainingMeasure",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_تيست_بريديكتيونس": "m6gp.Individual.Individual.getTestPredictions",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_تيست_ميسور": "m6gp.Individual.Individual.getTestMeasure",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_حجم": "m6gp.Individual.Individual.getSize",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_ديبث": "m6gp.Individual.Individual.getDepth",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_ديمينسيونس": "m6gp.Individual.Individual.getDimensions",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_رقم_من_دوميناتيد_سولوتيونس": "m6gp.Individual.Individual.getNumberOfDominatedSolutions",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_رقم_من_ديمينسيونس": "m6gp.Individual.Individual.getNumberOfDimensions",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_فيتنيسيس": "m6gp.Individual.Individual.getFitnesses",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_كابا": "m6gp.Individual.Individual.getKappa",
    "م_6_جب_ينديفيدوال_ينديفيدوال_جلب_وا_F": "m6gp.Individual.Individual.getWaF",
    "م_6_جب_ينديفيدوال_ينديفيدوال_فيت": "m6gp.Individual.Individual.fit",
    "م_6_جب_ينديفيدوال_ينديفيدوال_كالكولات": "m6gp.Individual.Individual.calculate",
    "م_6_جب_ينديفيدوال_ينديفيدوال_كونفيرت": "m6gp.Individual.Individual.convert",
}

M6GP_CONSTS = {
}

IMPORT_MODULES = ['m6gp', 'm6gp.GeneticOperators', 'm6gp.Individual', 'm6gp.M6GP', 'm6gp.MahalanobisDistanceClassifier', 'm6gp.Node']
IMPORT_CHECK = r"(?<![\w.])(?:m6gp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

M6GP_HELP = [
    "# m6gp - مكتبة m6gp للغة APL",
]

_M6GP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _m6gp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in M6GP_CONSTS:
        return M6GP_CONSTS[word]
    if word in M6GP_FUNCS:
        return M6GP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def M6GP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _M6GP_TOKEN.sub(_m6gp_replace, text)
