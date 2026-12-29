from dsl import *
BEATS=[
intro("e Today: buying clothes.",'une veste~a jacket~y'),
cl("e Give your size like this.|n Je fais du trente-huit.|e For shoes:|n Je chausse du quarante.",'Je fais du 38.~I’m a size 38.~g/Je chausse du 40.~I take size 40 shoes.~b'),
cl("e To avoid repeating a noun, swap it for a little word, placed before the verb.|n La veste ? Je la prends.|n Vous l'avez en bleu ?","Je la prends.~I’ll take it.~g/Vous l'avez en bleu ?~Do you have it in blue?~b"),
cl("e With two verbs, it goes before the second one.|n Je vais la prendre.",'Je vais la prendre.~I’m going to take it.~p'),
cl("e Too big or too small:|n Elle est trop grande.|n Elle est trop petite.",'trop grande~too big~o|trop petite~too small~b'),
cl("e The big numbers are sums. Seventy is sixty ten.|n Soixante-dix.|e Eighty is four twenties.|n Quatre-vingts.|n Quatre-vingt-dix.",'soixante-dix~70 = 60+10~g|quatre-vingts~80 = 4×20~b|quatre-vingt-dix~90~o',expr='surprised'),
*dialogue('shopping-for-clothes'),
q("How do you say: I will take them?","I’ll take them.","Je les prends."),
q("Say the number seventy five.","75","Soixante-quinze."),
q("How do you say: it suits me well?","It suits me.","Elle me va bien."),
outro(),
]
