"""Genera publicacion.json del Short s02. Ejecutar desde s02/."""
import json
desc = """😵 Una apuesta: tres días sin dormir. El día dos lees la misma frase once veces. El día tres metes el celular en la nevera. Y esa noche, la lámpara te saluda.

Historia animada. Es ficción.

📚 Dato real: en 1964, Randy Gardner, un estudiante de San Diego, estuvo unos 11 días sin dormir. Tuvo alucinaciones, se le olvidaban las palabras y confundió una señal de tránsito con una persona. Después durmió unas 14 horas seguidas. No lo intentes: dormir poco es peligroso.

👇 ¿Cuánto has aguantado sin dormir?

#shorts #historias #sueño #curiosidades #animacion #jxseng"""
pub = {'title': 'Aposté que aguantaba 3 DÍAS sin dormir 😵 #shorts', 'description': desc,
       'tags': ['sin dormir', 'randy gardner', 'apuesta', 'historia animada', 'curiosidades', 'shorts', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(pub['title'])
