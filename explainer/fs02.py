from dsl import *
BEATS=[
intro("e Today: why French words sound shorter than they look.",'petit~puh-TEE · small~y'),
cl("e The last consonant is usually silent.|n Petit.|n Trop.|n Beaucoup.",'petit~silent t~g|trop~silent p~b|beaucoup~silent p~o'),
cl("e Four letters are often pronounced. Remember the English word careful: C, R, F and L.|n Sac.|n Bonjour.|n Neuf.|n Hôtel.",'sac~C~g|bonjour~R~b/neuf~F~o|hôtel~L~p'),
cl("e Before a vowel sound, a silent letter can wake up and join the next word. This is liaison. S sounds like Z.|n Les amis.",'les‿amis~lay-za-MEE~g'),
cl("e N stays N, and T stays T.|n Un ami.|n Petit ami.",'un‿ami~uh-na-MEE~b|petit‿ami~puh-tee-ta-MEE~p'),
cl("e One warning. Never link after the word for and.|n Et un ami.",'et un ami~no T sound after “et”~o',expr='surprised'),
*dialogue('silent-letters-and-liaison'),
q("Say: the friends. Remember the link.","the friends","Les amis."),
q("Say: you have, politely.","you have","Vous avez."),
q("Say: small. Is the last letter heard?","small","Petit."),
outro(),
]
