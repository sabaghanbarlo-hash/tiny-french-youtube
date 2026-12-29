from dsl import *
BEATS=[
intro("e Today: telling the time.",'Quelle heure ?~What time?~y'),
cl("e Always start with: it is. Then the number, then the word for hour.|n Il est une heure.|n Il est trois heures.",'Il est une heure.~1:00~g/Il est trois heures.~3:00 · trwah-ZUHR~b'),
cl("e For half past and quarter past, add to the hour.|n Il est deux heures et demie.|n Il est deux heures et quart.",'deux heures et demie~2:30~g/deux heures et quart~2:15~b'),
cl("e For quarter to, take away from the next hour.|n Il est trois heures moins le quart.|n Trois heures moins dix.",'trois heures moins le quart~2:45~o/trois heures moins dix~2:50~p'),
cl("e Noon and midnight have their own words.|n Midi.|n Minuit.",'midi~noon~y|minuit~midnight~b'),
cl("e To say at what time something happens, use this little word.|n À sept heures.|n Le film est à huit heures.",'à sept heures~at 7:00~g/Le film est à huit heures.~The film is at 8.~b'),
*dialogue('telling-the-time'),
q("How do you say: it is half past four?","4:30","Il est quatre heures et demie."),
q("How do you say: it is quarter to nine?","8:45","Il est neuf heures moins le quart."),
q("How do you say: at noon?","at noon","À midi."),
outro(),
]
