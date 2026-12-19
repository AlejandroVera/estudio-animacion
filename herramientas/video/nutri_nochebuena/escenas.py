"""Pedidos de los dibujos de «Nochebuena» (Ana Cardo recibe fotos de la cena de sus pacientes). Imprime el JSON del lote."""
import json, sys
CENA = 'c7a5991a-6a39-4051-8425-a264f644e8b1'   # maestro: la cena de Nochebuena con su familia
ANA = 'ef479aa5-da33-4c52-a1c4-0f2ff3e774e5'    # Ana con el móvil (estilo)
EST = ('Same simple flat hand-drawn cartoon style, same thin pencil outlines and flat colours as the reference. ')
YO = 'EXACTLY the same young woman as the reference (round glasses, dark brown hair in a messy bun, green sweater with a big avocado print). '
MESA = ('Same Christmas Eve dining room, same table, same family (mother with grey-streaked bob and red cardigan, aunt with big curly '
        'blond hair and purple blouse, cousin with green beanie and beard, cousin with ponytail) as the reference. ')
FIN = ' Each person EXACTLY TWO arms and TWO hands. No text, no letters, no numbers anywhere.'
def r(i, refs, p):
    return {'index': i, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'resolution': '2k', 'use_unlim': False,
            'use_case': 'illustration', 'medias': [{'value': x, 'role': 'image_references'} for x in refs], 'prompt': EST + p + FIN}}
L = {
 'es_cena': (CENA, 'Keep EVERYTHING exactly the same. Change ONLY her mouth: closed, a small calm closed-mouth smile.'),
 'br_gamba': ([CENA], 'Close-up of a smartphone held in her two hands over the Christmas table, screen facing camera and filling most of the frame: a messaging app chat (plain coloured bubbles, no words) showing ONE photo of a single cooked pink prawn alone on a white plate, very serious photo. Christmas lights blurred behind.'),
 'es_sello': ([ANA], YO + 'She sits behind a small official desk like a customs officer, wearing an official peaked cap on top of her bun, serious face, closed mouth, looking at camera. On the desk in front of her lies ONE cooked pink prawn on a sheet of paper, like a document to approve. Her RIGHT hand holds a big rubber stamp raised in the air; her LEFT hand rests flat on the desk. Plain office wall behind.'),
 'es_contesta': ([CENA], MESA + YO + 'She sits at the near side of the table, waist up, facing camera, typing a reply on her phone with both thumbs, kind smile, closed mouth. The family keeps eating behind her.'),
 'es_lluvia': ([CENA], MESA + YO + 'She sits at the near side of the table, waist up, holding her phone with both hands, overwhelmed, eyebrows up, closed mouth: the phone vibrates like crazy (vibration lines) and many small photo thumbnails of food (ham, prawns, canapés, sweets) and plain notification bubbles fly out of the screen all around her head.'),
 'br_jamon': ([CENA], 'A police mugshot photo, full frame: a whole Spanish cured ham leg standing upright in front of a pale wall with horizontal height-chart lines (lines only, no numbers), photographed from the FRONT under a harsh flash, like a criminal suspect. Nothing else.'),
 'br_langostino': ([CENA], 'A phone photo filling the frame, seen from above: ONE big cooked langostino on a white plate with ONE golden euro coin placed right next to it for scale, on a Christmas tablecloth.'),
 'br_negra': ([CENA], MESA + YO + 'Close-up: she sits at the table holding her phone close, squinting at it, closed mouth, confused. The phone screen faces camera and shows an almost completely black, blurry photo with a big blurry pink fingertip covering one corner.'),
 'br_senora': ([ANA], 'A different woman, a patient: an older Spanish lady (60s, short silver curly hair, pearl necklace, burgundy blouse) at her own Christmas dinner table at home, leaning over with her phone very close to her patterned tablecloth to take a photo, her finger covering the camera lens, closed mouth, very serious. Her RIGHT hand holds the phone, her LEFT hand rests on the table. Normal person, not magenta.'),
 'es_mantel': ([CENA], MESA + YO + 'Waist up at the near side of the table, holding her phone in her LEFT hand, deadpan face looking straight at camera, flat unimpressed expression, closed mouth. Her RIGHT hand rests on the table.'),
 'br_polvoron': ([ANA], 'A different person, a patient: a Spanish man in his 40s with a round face, short dark hair and a red Christmas sweater with a reindeer, hiding in a small bathroom, sitting on the closed toilet lid, recording a voice message: his RIGHT hand holds his phone near his mouth, his LEFT hand holds ONE polvoron (a round crumbly Spanish shortbread wrapped in tissue paper). Guilty face, closed mouth, crumbs on his sweater. Normal person, not magenta.'),
 'es_vale': ([CENA], MESA + YO + 'Close-up from the chest up at the table: she holds her phone to her ear listening to a voice message, patient tired face, eyes half closed, closed mouth.'),
}
N = {
 'es_nada': ([CENA], MESA + YO + 'Waist up at the near side of the table: both hands raised at shoulder height in an exasperated "I did not ask" gesture, her phone in her RIGHT hand, eyebrows up, closed mouth.'),
 'es_chivato': ([CENA], MESA + YO + 'Waist up at the near side of the table, looking down at her phone held in both hands with one eyebrow raised, suspicious, closed mouth. The screen faces her (we see the back of the phone).'),
 'br_cunado': ([ANA], 'Another family\'s Christmas party in a living room: a Spanish man in his 50s with a thick moustache and a green Christmas sweater hides behind a big potted plant in the foreground on the left, whispering into his phone held near his mouth with his RIGHT hand, his LEFT hand parting the leaves, spying, closed mouth. In the background on the right, at a buffet table with trays of canapés, a woman (Maricarmen: red dress, black bob) eats a canapé with one hand and holds a plate with two more in the other. Normal people, not magenta.'),
 'es_mensaje': ([CENA], MESA + YO + 'Waist up at the near side of the table, typing a message on her phone with both thumbs, determined calm face, closed mouth.'),
 'br_silencio': ([CENA], 'Close-up of her phone lying face up on the Christmas tablecloth, screen dark and quiet with no notifications. A small cartoon cricket sits on top of the phone. Crumbs, a wine glass and a plate of prawns around.'),
 'es_apaga': ([CENA], MESA + YO + 'Waist up at the near side of the table: she holds her phone with both hands and presses the side button to turn it off, eyes closed, relieved, closed-mouth smile.'),
 'es_turron': ([CENA], MESA + YO + 'She sits at the near side of the table, waist up, holding a piece of Spanish turron (white nougat with almonds) in her RIGHT hand right in front of her OPEN mouth, about to bite. Behind her the whole family has frozen in silence, all staring at her, forks stopped in the air.'),
 'es_mirada': ([CENA], 'Point of view from her seat: across the table her mother, her aunt and her two cousins, exactly as in the reference, all frozen and staring straight at camera with wide eyes, forks and glasses stopped in the air, closed mouths. Same dining room, Christmas tree behind.'),
 'es_tia': ([CENA], 'Medium close-up of the aunt from the reference (big curly dyed-blond hair, purple blouse, gold necklace) at the Christmas table, leaning forward and pointing at camera with her RIGHT index finger, eyebrows raised, suspicious, closed mouth. Her LEFT hand holds a wine glass.'),
 'es_final': ([CENA], MESA + YO + 'Waist up at the near side of the table, frozen holding the piece of turron in her RIGHT hand near her closed mouth, deadpan face looking straight at camera, unimpressed. The family is blurred behind.'),
}
lote = L if sys.argv[1] == 'a' else N
base = 0 if sys.argv[1] == 'a' else 20
out = []
for i, (n, (refs, p)) in enumerate(lote.items()):
    refs = [refs] if isinstance(refs, str) else refs
    out.append(r(base + i, refs, p))
json.dump(out, open(f'/tmp/claude-0/-home-user-estudio-animacion/f37787d9-675c-5b49-acc7-71cab63b990b/scratchpad/lote_{sys.argv[1]}.json', 'w'))
print(' '.join(f'{base+i}:{n}' for i, n in enumerate(lote)))
