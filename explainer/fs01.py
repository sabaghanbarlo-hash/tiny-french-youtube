from dsl import *
BEATS=[
intro("e Today: the French alphabet and the little marks on letters.",'é è ç~accents~y'),
cl("e Listen to the vowels. These are the ones English speakers mix up.|n A.|n E.|n I.|n U.",'A~ah~g|E~uh~b|I~ee~o|U~ew~p'),
cl("e Now two pairs that swap places for English ears.|n G.|n J.|n V.|n W.",'G~zhay~g|J~zhee~b/V~vay~o|W~doo-bluh-vay~p'),
cl("e This accent on the E sounds like ay.|n Café.|e These two sound like eh.|n Très.|n Fête.",'é~café~g|è~très~b|ê~fête~b'),
cl("e The little tail under the C keeps it soft, like an S.|n Garçon.",'ç~garçon · sounds S~o'),
cl("e Some accents change no sound at all. They only tell two words apart.|n Ou.|n Où.",'ou~or~w|où~where~y',expr='surprised'),
cl("e When you spell a double letter, say the word two first.|n Deux T.",'deux T~double T~g'),
*dialogue('accents-and-the-alphabet'),
q("How do you say double N when spelling?","NN","Deux N."),
q("Which word means where?","where","Où."),
q("Ask how something is spelled.","How is it spelled?","Comment ça s'écrit ?"),
outro(),
]
