"""مولّد تلقائياً — مكتبة sly لـ APL.

مكتبة sly للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sly، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLY_FUNCS = {
    "سلي_است_AST": "sly.ast.AST",
    "سلي_دوكبارس_دوك_بارس_ميتا": "sly.docparse.DocParseMeta",
    "سلي_ليكس_باتيرن_خطأ": "sly.lex.PatternError",
    "سلي_ليكس_توكين": "sly.lex.Token",
    "سلي_ليكس_توكين_نص": "sly.lex.TokenStr",
    "سلي_ليكس_ليكس_خطأ": "sly.lex.LexError",
    "سلي_ليكس_ليكسير": "sly.lex.Lexer",
    "سلي_ليكس_ليكسير_اسحب_حالة": "sly.lex.Lexer.pop_state",
    "سلي_ليكس_ليكسير_بداية": "sly.lex.Lexer.begin",
    "سلي_ليكس_ليكسير_بوش_حالة": "sly.lex.Lexer.push_state",
    "سلي_ليكس_ليكسير_بويلد_خطأ": "sly.lex.LexerBuildError",
    "سلي_ليكس_ليكسير_توكينيز": "sly.lex.Lexer.tokenize",
    "سلي_ليكس_ليكسير_حالة_تشانج": "sly.lex.LexerStateChange",
    "سلي_ليكس_ليكسير_خطأ": "sly.lex.Lexer.error",
    "سلي_ليكس_ليكسير_ميتا": "sly.lex.LexerMeta",
    "سلي_ليكس_ليكسير_ميتا_قاموس": "sly.lex.LexerMetaDict",
    "سلي_ياك_LALR_خطأ": "sly.yacc.LALRError",
    "سلي_ياك_LR_تابل": "sly.yacc.LRTable",
    "سلي_ياك_LR_تابل_أضف_لالر_لوكاهيدس": "sly.yacc.LRTable.add_lalr_lookaheads",
    "سلي_ياك_LR_تابل_أضف_لوكاهيدس": "sly.yacc.LRTable.add_lookaheads",
    "سلي_ياك_LR_تابل_جد_نونتيرمينال_ترانسيتيونس": "sly.yacc.LRTable.find_nonterminal_transitions",
    "سلي_ياك_LR_تابل_در_ريلاتيون": "sly.yacc.LRTable.dr_relation",
    "سلي_ياك_LR_تابل_ريدس_ريلاتيون": "sly.yacc.LRTable.reads_relation",
    "سلي_ياك_LR_تابل_كومبوت_اقرأ_سيتس": "sly.yacc.LRTable.compute_read_sets",
    "سلي_ياك_LR_تابل_كومبوت_فولو_سيتس": "sly.yacc.LRTable.compute_follow_sets",
    "سلي_ياك_LR_تابل_كومبوت_لوكباك_ينكلوديس": "sly.yacc.LRTable.compute_lookback_includes",
    "سلي_ياك_LR_تابل_كومبوت_نولابل_نونتيرمينالس": "sly.yacc.LRTable.compute_nullable_nonterminals",
    "سلي_ياك_LR_تابل_لر_0_جوتو": "sly.yacc.LRTable.lr0_goto",
    "سلي_ياك_LR_تابل_لر_0_عناصر": "sly.yacc.LRTable.lr0_items",
    "سلي_ياك_LR_تابل_لر_0_كلوسور": "sly.yacc.LRTable.lr0_closure",
    "سلي_ياك_LR_تابل_لر_بارس_تابل": "sly.yacc.LRTable.lr_parse_table",
    "سلي_ياك_LR_عنصر": "sly.yacc.LRItem",
    "سلي_ياك_بارسير": "sly.yacc.Parser",
    "سلي_ياك_بارسير_بارس": "sly.yacc.Parser.parse",
    "سلي_ياك_بارسير_خطأ": "sly.yacc.Parser.error",
    "سلي_ياك_بارسير_ريستارت": "sly.yacc.Parser.restart",
    "سلي_ياك_بارسير_سطر_بوسيتيون": "sly.yacc.Parser.line_position",
    "سلي_ياك_بارسير_فهرس_بوسيتيون": "sly.yacc.Parser.index_position",
    "سلي_ياك_بارسير_ميتا": "sly.yacc.ParserMeta",
    "سلي_ياك_بارسير_ميتا_قاموس": "sly.yacc.ParserMetaDict",
    "سلي_ياك_بارسير_يروك": "sly.yacc.Parser.errok",
    "سلي_ياك_برودوكتيون": "sly.yacc.Production",
    "سلي_ياك_برودوكتيون_لر_عنصر": "sly.yacc.Production.lr_item",
    "سلي_ياك_ترافيرس": "sly.yacc.traverse",
    "سلي_ياك_جرامار": "sly.yacc.Grammar",
    "سلي_ياك_جرامار_أضف_برودوكتيون": "sly.yacc.Grammar.add_production",
    "سلي_ياك_جرامار_بويلد_لريتيمس": "sly.yacc.Grammar.build_lritems",
    "سلي_ياك_جرامار_جد_ونريتشابل": "sly.yacc.Grammar.find_unreachable",
    "سلي_ياك_جرامار_خطأ": "sly.yacc.GrammarError",
    "سلي_ياك_جرامار_ضبط_بدء": "sly.yacc.Grammar.set_start",
    "سلي_ياك_جرامار_ضبط_بريسيدينك": "sly.yacc.Grammar.set_precedence",
    "سلي_ياك_جرامار_كومبوت_أول": "sly.yacc.Grammar.compute_first",
    "سلي_ياك_جرامار_كومبوت_فولو": "sly.yacc.Grammar.compute_follow",
    "سلي_ياك_جرامار_ونديفينيد_سيمبولس": "sly.yacc.Grammar.undefined_symbols",
    "سلي_ياك_جرامار_ونوسيد_بريسيدينك": "sly.yacc.Grammar.unused_precedence",
    "سلي_ياك_جرامار_ونوسيد_تيرمينالس": "sly.yacc.Grammar.unused_terminals",
    "سلي_ياك_جرامار_ونوسيد_روليس": "sly.yacc.Grammar.unused_rules",
    "سلي_ياك_جرامار_ينفينيت_سيكليس": "sly.yacc.Grammar.infinite_cycles",
    "سلي_ياك_ديجراف": "sly.yacc.digraph",
    "سلي_ياك_ريغتموست_تيرمينال": "sly.yacc.rightmost_terminal",
    "سلي_ياك_سلي_لوجير": "sly.yacc.SlyLogger",
    "سلي_ياك_سلي_لوجير_خطأ": "sly.yacc.SlyLogger.error",
    "سلي_ياك_سلي_لوجير_ديبوج": "sly.yacc.SlyLogger.debug",
    "سلي_ياك_سلي_لوجير_كريتيكال": "sly.yacc.SlyLogger.critical",
    "سلي_ياك_سلي_لوجير_معلومات": "sly.yacc.SlyLogger.info",
    "سلي_ياك_سلي_لوجير_وارنينج": "sly.yacc.SlyLogger.warning",
    "سلي_ياك_ياك_برودوكتيون": "sly.yacc.YaccProduction",
    "سلي_ياك_ياك_خطأ": "sly.yacc.YaccError",
    "سلي_ياك_ياك_سيمبول": "sly.yacc.YaccSymbol",
}

SLY_CONSTS = {
    "سلي_ياك_ERROR_COUNT": "sly.yacc.ERROR_COUNT",
    "سلي_ياك_ماكسينت": "sly.yacc.MAXINT",
}

IMPORT_MODULES = ['sly', 'sly.ast', 'sly.docparse', 'sly.lex', 'sly.yacc']
IMPORT_CHECK = r"(?<![\w.])(?:sly)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLY_HELP = [
    "# sly - مكتبة sly للغة APL",
]

_SLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sly_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLY_CONSTS:
        return SLY_CONSTS[word]
    if word in SLY_FUNCS:
        return SLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLY_TOKEN.sub(_sly_replace, text)
