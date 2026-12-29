from fg_common import *
BEATS=[
 B('intro',[n('Salut !'),e('Today: introduce yourself. Your name, your nationality, your home and your languages.')],[[c('Je m’appelle…','My name is…','green',0,100)]],wave=True),
 B('street',[e('To ask a friend their name:'),('f','Comment tu t’appelles ?'),e('Answer like this.'),n('Je m’appelle Marinette.')],[[c('Comment tu t’appelles ?','What’s your name?','blue',1,62)],[c('Je m’appelle Marinette.','My name is Marinette.','green',3,62)]],friend='Adrien'),
 B('class',[e('Nationalities change for a woman. Add an E, and listen: a new sound appears at the end.'),n('Je suis français.'),n('Je suis française.'),n('Je suis canadienne.')],[[c('français','a man','blue',1,90),c('française','a woman · Z sound','pink',2,90)],[c('canadien → canadienne','','yellow',3,70)]],pose='point'),
 B('class',[e('To say which city you live in, use this.'),n('J’habite à Lyon.'),e('To say where you come from:'),n('Je viens de Paris.')],[[c('J’habite à Lyon.','I live in Lyon.','green',1,80)],[c('Je viens de Paris.','I come from Paris.','orange',3,80)]],pose='point'),
 B('class',[e('Countries have a gender too. For a feminine country, keep the short word. For a masculine one, it changes.'),n('Je viens de France.'),n('Je viens du Canada.')],[[c('Je viens de France.','la France · feminine','pink',1,70)],[c('Je viens du Canada.','le Canada · de + le = du','blue',2,70)]],expr='surprised'),
 B('class',[e('For languages, just name the language. No word for the is needed.'),n('Je parle français.'),e('To be modest, add a little.'),n('Je parle un peu anglais.')],[[c('Je parle français.','I speak French.','green',1,80)],[c('Je parle un peu anglais.','I speak a little English.','blue',3,70)]]),
 *dialogue('introducing-yourself'),
 quiz('How do you say: I live in Paris?','I live in Paris.','J’habite à Paris.'),
 quiz('A woman says she is French. How?','I am French.','Je suis française.'),
 quiz('How do you say: I come from Canada?','I come from Canada.','Je viens du Canada.'),
 B('intro',[e('Great work! Now introduce yourself out loud.'),n('À bientôt !')],[[c('À bientôt !','See you soon!','yellow',1,110)]],wave=True,expr='joy'),
]
