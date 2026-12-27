from fg_common import *
BEATS=[
 B('intro',[n('Salut !'),e('This lesson is about the verb'),n('avoir.'),e('To have. French also uses it where English says to be: for your age, and for being hungry or cold.')],[[c('avoir','to have','yellow',2,150)]],wave=True),
 B('class',[e('First, one person. Before a vowel, the word for I loses its E.'),n('J’ai.'),e('I have.'),n('Tu as.'),e('You have.'),n('Il a, elle a.'),e('He has, she has.')],[[c('j’ai','I have','green',1),c('tu as','you have','blue',3)],[c('il a','he has','orange',5),c('elle a','she has','pink',5)]],pose='point'),
 B('class',[e('In the plural, a silent S wakes up, sounds like a Z, and joins the next word.'),n('Nous avons.'),n('Vous avez.'),n('Ils ont.')],[[c('nous‿avons','we have · noo-za-VOHN','green',1)],[c('vous‿avez','you have · voo-za-VAY','blue',2)],[c('ils‿ont','they have · eel-ZOHN','orange',3)]],pose='point'),
 B('class',[e('That Z matters. Compare: they have, with a Z, and they are, with an S.'),n('Ils ont.'),n('Ils sont.')],[[c('ils ont','they HAVE · Z sound','orange',1,100),c('ils sont','they ARE · S sound','blue',2,100)]],expr='surprised'),
 B('street',[e('In French you do not say I am twenty. You say I have twenty years.'),n('J’ai vingt ans.'),e('Never drop the word for years. To ask a friend:'),n('Tu as quel âge ?'),e('Politely:'),n('Quel âge avez-vous ?')],[[c('J’ai vingt ans.','I am 20. (I have 20 years.)','green',1)],[c('Tu as quel âge ?','How old are you?','blue',3,66)],[c('Quel âge avez-vous ?','How old are you? (polite)','orange',5,66)]],friend='Adrien'),
 B('class',[e('Some feelings work the same way. You have hunger, you have thirst.'),n('J’ai faim.'),n('J’ai soif.'),n('J’ai chaud.'),n('J’ai froid.')],[[c('J’ai faim.','I’m hungry.','green',1),c('J’ai soif.','I’m thirsty.','blue',2)],[c('J’ai chaud.','I’m hot.','orange',3),c('J’ai froid.','I’m cold.','pink',4)]],pose='point'),
 B('class',[e('Two more.'),n('J’ai sommeil.'),n('J’ai peur.'),e('To say very, add this word.'),n('J’ai très faim.')],[[c('J’ai sommeil.','I’m sleepy.','blue',1),c('J’ai peur.','I’m scared.','pink',2)],[c('J’ai très faim.','I’m very hungry.','green',4)]]),
 B('street',[e('Careful. If you feel cold, use this verb. If the weather is cold, French says it makes cold.'),n('J’ai froid.'),n('Il fait froid.')],[[c('J’ai froid.','I feel cold.','blue',1,96)],[c('Il fait froid.','The weather is cold.','orange',2,96)]],expr='surprised'),
 *dialogue('the-verb-avoir'),
 quiz('How do you say: I am twenty?','I am twenty.','J’ai vingt ans.'),
 quiz('How do you say: she is cold?','She is cold.','Elle a froid.'),
 quiz('How do you say: they have a cat?','They have a cat.','Ils ont un chat.'),
 B('intro',[e('Great work! Remember: for age and hunger, French uses to have.'),n('À bientôt !')],[[c('À bientôt !','See you soon!','yellow',1,110)]],wave=True,expr='joy'),
]
