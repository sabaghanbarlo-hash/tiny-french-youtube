from dsl import *
BEATS=[
intro("e Today: the days of the week.",'lundi~Monday~y'),
cl("e Here they are, starting on Monday.|n Lundi, mardi, mercredi, jeudi.|n Vendredi, samedi, dimanche.",'lundi~Mon~g|mardi~Tue~g|mercredi~Wed~g|jeudi~Thu~g/vendredi~Fri~b|samedi~Sat~b|dimanche~Sun~b'),
cl("e In French they take a small letter.|n Lundi.",'lundi~no capital~y'),
cl("e A day on its own means this coming one.|n Samedi, je travaille.|e With the word for the, it means every week.|n Le samedi, je dors.",'Samedi~this Saturday~g/le samedi~on Saturdays~p'),
cl("e To ask what day it is:|n Quel jour sommes-nous ?|n Nous sommes jeudi.",'Quel jour sommes-nous ?~What day is it?~b/Nous sommes jeudi.~It’s Thursday.~g'),
cl("e Yesterday, today, tomorrow.|n Hier.|n Aujourd'hui.|n Demain.","hier~yesterday~o|aujourd'hui~today~g|demain~tomorrow~b"),
*dialogue('days-and-today'),
q("How do you say: on Sundays, I sleep?","On Sundays I sleep.","Le dimanche, je dors."),
q("How do you say: tomorrow is Friday?","Tomorrow is Friday.","Demain, c'est vendredi."),
q("How do you say: yesterday was Wednesday?","Yesterday was Wednesday.","Hier, c'était mercredi."),
outro(),
]
