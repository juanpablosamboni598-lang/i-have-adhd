"""Genera publicacion.json del Short s01 (Dos hermanos). Ejecutar desde s01/."""
import json
desc = """Dos hermanos. Uno eligió ser el mejor en todo. El otro eligió ser feliz vendiendo helados. ¿Quién ganó de verdad? 🍦🏆

Historia animada. Es ficción.

📚 Dato real: el Estudio de Harvard sobre el Desarrollo Adulto sigue a cientos de personas desde 1938. Su conclusión principal es que las relaciones cercanas predicen una vida feliz y sana más que el dinero o la fama (Waldinger y Schulz, "The Good Life", 2023).

👇 ¿Tú elegirías ser el mejor… o ser feliz?

#shorts #historias #hermanos #felicidad #historiasanimadas #animacion #jxseng"""
pub = {'title': 'Uno eligió GANAR, el otro ser FELIZ 🍦🏆 #shorts', 'description': desc,
       'tags': ['shorts', 'historias', 'hermanos', 'felicidad', 'historia animada', 'animación', 'reflexión',
                'estudio de harvard', 'éxito', 'jxseng']}
json.dump(pub, open('publicacion.json', 'w'), ensure_ascii=False, indent=1)
print(desc)
