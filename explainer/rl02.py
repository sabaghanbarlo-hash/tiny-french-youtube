from dsl import *
BEATS=[
intro("e Today: shopping at the market.",'le marché~the market~y'),
cl("e To ask politely, say: I would like.|n Je voudrais un café.|n Je voudrais des tomates, s'il vous plaît.","Je voudrais un café.~I’d like a coffee.~g/Je voudrais des tomates, s'il vous plaît.~Tomatoes, please.~b"),
cl("e For some, the word depends on the noun.|n Du pain.|n De la salade.|n De l'eau.|n Des fraises.","du pain~some bread~g|de la salade~some salad~p/de l'eau~some water~b|des fraises~some strawberries~o"),
cl("e But after an amount, use only one short word.|n Un kilo de pommes.|n Une bouteille d'eau.|n Beaucoup de fruits.","un kilo de pommes~a kilo of apples~g/une bouteille d'eau~a bottle of water~b/beaucoup de fruits~lots of fruit~o",expr='surprised'),
cl("e Prices are often given per item.|n Quatre euros la barquette.",'quatre euros la barquette~4 € a punnet~y'),
*dialogue('at-the-market'),
q("Ask politely for a kilo of apples.","A kilo of apples, please.","Je voudrais un kilo de pommes, s'il vous plaît."),
q("How do you say: some water?","some water","De l'eau."),
q("How do you say: that is all, thank you?","That’s all, thanks.","C'est tout, merci."),
outro(),
]
