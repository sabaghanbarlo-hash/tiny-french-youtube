from dsl import *
BEATS=[
intro("e Today: taking a taxi.",'un taxi~a taxi~y'),
cl("e To give a destination, just say to, the place, and please.|n À la gare, s'il vous plaît.|n À l'aéroport, s'il vous plaît.","À la gare, s'il vous plaît.~To the station, please.~g/À l'aéroport, s'il vous plaît.~To the airport, please.~b"),
cl("e Ask if it is far.|n C'est loin ?|n C'est près d'ici.","C'est loin ?~Is it far?~o/C'est près d'ici.~It’s near here.~g"),
cl("e For how long, or how much, add about.|n C'est à dix minutes.|n Environ quinze euros.","C'est à dix minutes.~It’s ten minutes away.~b/environ quinze euros~about 15 €~y"),
cl("e A polite request is: you can, plus the plain verb.|n Vous pouvez m'aider ?","Vous pouvez m'aider ?~Can you help me?~g"),
cl("e To give a polite instruction, drop the word for you.|n Arrêtez-vous ici, s'il vous plaît.","Arrêtez-vous ici, s'il vous plaît.~Stop here, please.~p"),
*dialogue('taking-a-taxi'),
q("How do you say: to the hotel, please?","To the hotel, please.","À l'hôtel, s'il vous plaît."),
q("How do you ask: is it far?","Is it far?","C'est loin ?"),
q("How do you ask: do you accept cards?","Do you take cards?","Vous acceptez la carte ?"),
outro(),
]
