meme_dict = {'LOL': 'Una respuesta común a algo gracioso',
            'CRINGE': 'Algo excepcionalmente raro o embarazoso',
            'XD': 'Risa sarcástica',
            ':3': 'Es una carita',
            'LAG': 'Cuando un juego va a pocos FPS',
            'MANCO': 'Jugar mal',
            'MAMADO': 'Estar bien fuerte',
            'BUG': 'Un error en un juego',
            'ROL': 'Actuar como si fueras otra persona',
            'CREEPY': 'Aterrador, siniestro',
            'RGB': 'Que cambia de color a los del arcoiris',
            'RNG': 'Aleatorio'}

for clave in meme_dict:
    word = input("Escribe una palabra que no entiendas: ").upper()
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        # ¿Qué hacer si no se encuentra la palabra?
        print('Esa palabra no esta dentro de las que tenemos intenta otra')
