from dsl import *
BEATS=[
intro("e Today: your daily routine, with verbs that point back at you.",'se lever~to get up~y'),
cl("e These verbs carry an extra little pronoun. Think: I get myself up.|n Je me lève.|n Tu te lèves.|n Il se lève.",'je me lève~I get up~g|tu te lèves~you get up~b|il se lève~he gets up~o'),
cl("e Plural.|n Nous nous levons.|n Vous vous levez.|n Ils se lèvent.",'nous nous levons~we get up~g|vous vous levez~you get up~b/ils se lèvent~they get up~p'),
cl("e Before a vowel, the little word shortens.|n Je m'habille.|n Il s'habille.","je m'habille~I get dressed~g|il s'habille~he gets dressed~b"),
cl("e For not, put the first word before the little pronoun.|n Je ne me lève pas tôt.","Je ne me lève pas tôt.~I don’t get up early.~p",expr='surprised'),
cl("e To tell your morning in order, use first, then, and finally.|n D'abord, je me lève.|n Puis, je me douche.|n Enfin, je déjeune.","D'abord, je me lève.~First~g/Puis, je me douche.~Then~b/Enfin, je déjeune.~Finally~o"),
*dialogue('my-morning-routine'),
q("How do you say: I get up at seven?","I get up at seven.","Je me lève à sept heures."),
q("How do you say: she goes to bed late?","She goes to bed late.","Elle se couche tard."),
q("How do you say: I get dressed?","I get dressed.","Je m'habille."),
outro(),
]
