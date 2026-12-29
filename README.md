Last updated: 2026-12-04

# مكتبة sly للغة APL

مكتبة sly للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sly`.

## التثبيت

```
عمار مكتبة تحميل sly
```

أو من داخل مشروعك:

```apl
استورد sly
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sly`، فلازم تكون متسطبة:

```
pip install sly
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 69، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سلي_است_AST` | `sly.ast.AST` | دالة |
| `سلي_دوكبارس_دوك_بارس_ميتا` | `sly.docparse.DocParseMeta` | دالة |
| `سلي_ليكس_باتيرن_خطأ` | `sly.lex.PatternError` | دالة |
| `سلي_ليكس_توكين` | `sly.lex.Token` | دالة |
| `سلي_ليكس_توكين_نص` | `sly.lex.TokenStr` | دالة |
| `سلي_ليكس_ليكس_خطأ` | `sly.lex.LexError` | دالة |
| `سلي_ليكس_ليكسير` | `sly.lex.Lexer` | دالة |
| `سلي_ليكس_ليكسير_اسحب_حالة` | `sly.lex.Lexer.pop_state` | دالة |
| `سلي_ليكس_ليكسير_بداية` | `sly.lex.Lexer.begin` | دالة |
| `سلي_ليكس_ليكسير_بوش_حالة` | `sly.lex.Lexer.push_state` | دالة |
| `سلي_ليكس_ليكسير_بويلد_خطأ` | `sly.lex.LexerBuildError` | دالة |
| `سلي_ليكس_ليكسير_توكينيز` | `sly.lex.Lexer.tokenize` | دالة |
| `سلي_ليكس_ليكسير_حالة_تشانج` | `sly.lex.LexerStateChange` | دالة |
| `سلي_ليكس_ليكسير_خطأ` | `sly.lex.Lexer.error` | دالة |
| `سلي_ليكس_ليكسير_ميتا` | `sly.lex.LexerMeta` | دالة |
| `سلي_ليكس_ليكسير_ميتا_قاموس` | `sly.lex.LexerMetaDict` | دالة |
| `سلي_ياك_LALR_خطأ` | `sly.yacc.LALRError` | دالة |
| `سلي_ياك_LR_تابل` | `sly.yacc.LRTable` | دالة |
| `سلي_ياك_LR_تابل_أضف_لالر_لوكاهيدس` | `sly.yacc.LRTable.add_lalr_lookaheads` | دالة |
| `سلي_ياك_LR_تابل_أضف_لوكاهيدس` | `sly.yacc.LRTable.add_lookaheads` | دالة |
| `سلي_ياك_LR_تابل_جد_نونتيرمينال_ترانسيتيونس` | `sly.yacc.LRTable.find_nonterminal_transitions` | دالة |
| `سلي_ياك_LR_تابل_در_ريلاتيون` | `sly.yacc.LRTable.dr_relation` | دالة |
| `سلي_ياك_LR_تابل_ريدس_ريلاتيون` | `sly.yacc.LRTable.reads_relation` | دالة |
| `سلي_ياك_LR_تابل_كومبوت_اقرأ_سيتس` | `sly.yacc.LRTable.compute_read_sets` | دالة |
| `سلي_ياك_LR_تابل_كومبوت_فولو_سيتس` | `sly.yacc.LRTable.compute_follow_sets` | دالة |
| `سلي_ياك_LR_تابل_كومبوت_لوكباك_ينكلوديس` | `sly.yacc.LRTable.compute_lookback_includes` | دالة |
| `سلي_ياك_LR_تابل_كومبوت_نولابل_نونتيرمينالس` | `sly.yacc.LRTable.compute_nullable_nonterminals` | دالة |
| `سلي_ياك_LR_تابل_لر_0_جوتو` | `sly.yacc.LRTable.lr0_goto` | دالة |
| `سلي_ياك_LR_تابل_لر_0_عناصر` | `sly.yacc.LRTable.lr0_items` | دالة |
| `سلي_ياك_LR_تابل_لر_0_كلوسور` | `sly.yacc.LRTable.lr0_closure` | دالة |
| `سلي_ياك_LR_تابل_لر_بارس_تابل` | `sly.yacc.LRTable.lr_parse_table` | دالة |
| `سلي_ياك_LR_عنصر` | `sly.yacc.LRItem` | دالة |
| `سلي_ياك_بارسير` | `sly.yacc.Parser` | دالة |
| `سلي_ياك_بارسير_بارس` | `sly.yacc.Parser.parse` | دالة |
| `سلي_ياك_بارسير_خطأ` | `sly.yacc.Parser.error` | دالة |
| `سلي_ياك_بارسير_ريستارت` | `sly.yacc.Parser.restart` | دالة |
| `سلي_ياك_بارسير_سطر_بوسيتيون` | `sly.yacc.Parser.line_position` | دالة |
| `سلي_ياك_بارسير_فهرس_بوسيتيون` | `sly.yacc.Parser.index_position` | دالة |
| `سلي_ياك_بارسير_ميتا` | `sly.yacc.ParserMeta` | دالة |
| `سلي_ياك_بارسير_ميتا_قاموس` | `sly.yacc.ParserMetaDict` | دالة |
| `سلي_ياك_بارسير_يروك` | `sly.yacc.Parser.errok` | دالة |
| `سلي_ياك_برودوكتيون` | `sly.yacc.Production` | دالة |
| `سلي_ياك_برودوكتيون_لر_عنصر` | `sly.yacc.Production.lr_item` | دالة |
| `سلي_ياك_ترافيرس` | `sly.yacc.traverse` | دالة |
| `سلي_ياك_جرامار` | `sly.yacc.Grammar` | دالة |
| `سلي_ياك_جرامار_أضف_برودوكتيون` | `sly.yacc.Grammar.add_production` | دالة |
| `سلي_ياك_جرامار_بويلد_لريتيمس` | `sly.yacc.Grammar.build_lritems` | دالة |
| `سلي_ياك_جرامار_جد_ونريتشابل` | `sly.yacc.Grammar.find_unreachable` | دالة |
| `سلي_ياك_جرامار_خطأ` | `sly.yacc.GrammarError` | دالة |
| `سلي_ياك_جرامار_ضبط_بدء` | `sly.yacc.Grammar.set_start` | دالة |
| `سلي_ياك_جرامار_ضبط_بريسيدينك` | `sly.yacc.Grammar.set_precedence` | دالة |
| `سلي_ياك_جرامار_كومبوت_أول` | `sly.yacc.Grammar.compute_first` | دالة |
| `سلي_ياك_جرامار_كومبوت_فولو` | `sly.yacc.Grammar.compute_follow` | دالة |
| `سلي_ياك_جرامار_ونديفينيد_سيمبولس` | `sly.yacc.Grammar.undefined_symbols` | دالة |
| `سلي_ياك_جرامار_ونوسيد_بريسيدينك` | `sly.yacc.Grammar.unused_precedence` | دالة |
| `سلي_ياك_جرامار_ونوسيد_تيرمينالس` | `sly.yacc.Grammar.unused_terminals` | دالة |
| `سلي_ياك_جرامار_ونوسيد_روليس` | `sly.yacc.Grammar.unused_rules` | دالة |
| `سلي_ياك_جرامار_ينفينيت_سيكليس` | `sly.yacc.Grammar.infinite_cycles` | دالة |
| `سلي_ياك_ديجراف` | `sly.yacc.digraph` | دالة |
| `سلي_ياك_ريغتموست_تيرمينال` | `sly.yacc.rightmost_terminal` | دالة |
| `سلي_ياك_سلي_لوجير` | `sly.yacc.SlyLogger` | دالة |
| `سلي_ياك_سلي_لوجير_خطأ` | `sly.yacc.SlyLogger.error` | دالة |
| `سلي_ياك_سلي_لوجير_ديبوج` | `sly.yacc.SlyLogger.debug` | دالة |
| `سلي_ياك_سلي_لوجير_كريتيكال` | `sly.yacc.SlyLogger.critical` | دالة |
| `سلي_ياك_سلي_لوجير_معلومات` | `sly.yacc.SlyLogger.info` | دالة |
| `سلي_ياك_سلي_لوجير_وارنينج` | `sly.yacc.SlyLogger.warning` | دالة |
| `سلي_ياك_ياك_برودوكتيون` | `sly.yacc.YaccProduction` | دالة |
| `سلي_ياك_ياك_خطأ` | `sly.yacc.YaccError` | دالة |
| `سلي_ياك_ياك_سيمبول` | `sly.yacc.YaccSymbol` | دالة |
| `سلي_ياك_ERROR_COUNT` | `sly.yacc.ERROR_COUNT` | ثابت |
| `سلي_ياك_ماكسينت` | `sly.yacc.MAXINT` | ثابت |
