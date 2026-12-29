from fg_common import *
BEATS=[
 B('intro',[n('Salut !'),e('Today: how to greet people, ask how they are, and answer.')],[[c('Bonjour !','Hello!','green',0,120)]],wave=True),
 B('street',[e('From morning until evening, say'),n('Bonjour !'),e('Once it is evening, switch to'),n('Bonsoir !')],[[c('Bonjour','morning and daytime','yellow',1,96),c('Bonsoir','evening','blue',3,96)]],friend='Adrien'),
 B('class',[e('With friends and family there is a relaxed word. It means both hi and bye.'),n('Salut !'),e('With a shopkeeper or someone older, stay polite.'),n('Au revoir, madame.')],[[c('Salut !','hi and bye · friends','pink',1,100)],[c('Au revoir, madame.','Goodbye, madam. · polite','green',3,70)]],pose='point'),
 B('class',[e('Do not confuse two night time phrases. One greets, the other is for going to bed.'),n('Bonsoir.'),n('Bonne nuit.')],[[c('Bonsoir','good evening · hello','blue',1,96),c('Bonne nuit','good night · to bed','orange',2,96)]],expr='surprised'),
 B('street',[e('To ask how someone is, say'),n('Ça va ?'),e('You can answer with the same words. Here are three answers, from fine to great.'),n('Ça va.'),n('Ça va bien.'),n('Ça va très bien !')],[[c('Ça va ?','How are you?','yellow',1,100)],[c('Ça va.','Fine.','white',3,60),c('Ça va bien.','I’m well.','green',4,60),c('Ça va très bien !','Very well!','blue',5,60)]],friend='Adrien'),
 B('class',[e('Then give the question back. To a friend:'),n('Et toi ?'),e('To a stranger or an older person:'),n('Et vous ?')],[[c('Et toi ?','And you? · friend','blue',1,110),c('Et vous ?','And you? · polite','orange',3,110)]],pose='point'),
 *dialogue('greetings-through-the-day'),
 quiz('It is evening. How do you greet someone?','Good evening!','Bonsoir !'),
 quiz('A friend asks how you are. Say you are well, and ask back.','I’m well. And you?','Ça va bien. Et toi ?'),
 quiz('You leave a shop. What do you say politely?','Goodbye, madam.','Au revoir, madame.'),
 B('intro',[e('Great work! Try these today.'),n('À demain !')],[[c('À demain !','See you tomorrow!','yellow',1,110)]],wave=True,expr='joy'),
]
