"""Peticiones de dibujos de «Microbiota» (prompts) -> imprime JSON para generate_image_batch."""
import json, sys
M = '57063517-aa7a-4079-a2dc-219a640932e2'   # maestro: consulta con Ana y la paciente
ANA = 'f7354422-2484-4407-b2e4-cbadf362d99a'  # Ana de pie (nutri_delgado/img/es_ana.jpg)
EST = ('Same simple flat hand-drawn cartoon style, same line and flat colours as the reference. Same characters when they appear: '
       'the nutritionist (round glasses, dark brown hair in a bun, green sweater with a big avocado print, blue jeans) and the patient '
       '(short curly copper-red hair, round glasses, lilac sweater, small gold hoop earrings). Simple round faces, big round eyes with '
       'dot pupils, small closed mouths unless said otherwise. ')
FIN = ' Each person EXACTLY TWO arms and TWO hands. No text, no letters, no numbers, no labels anywhere: every label and price tag is blank.'
E = {
 'br_bote': ([M], 'Close-up: the patient\'s two hands hold a big plain white tub with its lid off, full of bright fluorescent green powder, a few sparkles around it, the office softly out of focus behind.'),
 'es_pp_paciente': ([M], 'Close-up from the chest up of the patient in the office, hugging the plain tub of green powder against her chest with both arms, proud satisfied face looking to the right towards the nutritionist (off frame), small closed mouth.'),
 'es_huele': ([M, ANA], 'Medium shot of the nutritionist alone sitting at her desk in the same office, she holds the open plain tub of green powder close under her nose with both hands and sniffs it, eyebrows raised, curious.'),
 'br_golf': ([M], 'Top view looking down into the open plain white tub: the bright green powder inside looks exactly like a tiny golf course, with a tiny red flag on a pole in a little hole, a tiny white golf ball and a tiny golf cart, short green grass texture.'),
 'es_explica': ([M], 'Over-the-shoulder shot from behind the patient (we see her curly red hair and lilac shoulder in the foreground, left), looking at the nutritionist behind the desk who explains with one index finger raised, friendly. The plain tub of green powder sits on the desk between them.'),
 'es_uno': ([M, ANA], 'The nutritionist standing in her office facing camera, holding up ONE finger with her right hand and in her left hand a glass jar of cooked chickpeas, cheerful.'),
 'br_garbanzos': ([M], 'Supermarket aisle with shelves of glass jars of cooked chickpeas and lentils. The nutritionist\'s hand (green avocado sweater sleeve) takes one jar of chickpeas from the shelf. A small BLANK white price tag on the shelf edge in front of the jar.'),
 'br_bacterias': ([M], 'Cute cartoon inside of the intestine, pink soft walls: a group of small round friendly bacteria with tiny faces and little arms (green, blue, orange, purple) happily eating long strings of fibre that come from chickpeas, munching.'),
 'br_tapa': ([M, ANA], 'The nutritionist at a simple kitchen counter twisting open the lid of a glass jar of cooked chickpeas with both hands, a bowl ready next to it.'),
 'es_dos': ([M, ANA], 'The nutritionist at a colourful vegetable market stall, facing camera, holding a wicker basket on her arm full of many DIFFERENT vegetables (carrot, broccoli, aubergine, red pepper, leek, beetroot, tomatoes, spinach) and holding up TWO fingers with her free hand.'),
 'br_bacterias_var': ([M], 'Cute cartoon inside of the intestine, pink soft walls: a big crowd of very VARIED happy bacteria, all different shapes and colours (round, long, spiky, star shaped; green, blue, orange, purple, yellow, pink), having a party with confetti.'),
 'es_tres': ([M, ANA], 'The nutritionist in her office facing camera, holding in her right hand a plain white pot of natural yogurt and in her left hand a plain glass bottle of kefir with a blank label, smiling.'),
 'br_stanford': ([M], 'A university study room: a long table with eight diverse adults sitting side by side, each eating from a bowl of yogurt with a spoon, a big wall calendar with ten weeks crossed out with red crosses (no numbers), a researcher in a white coat with a clipboard watching.'),
 'es_vaca': ([M, ANA], 'The nutritionist in her office facing camera, pushing away with one flat hand the plain tub of green powder on the desk, with a disgusted little face; in her other hand a yogurt pot with a big cartoon cow drawing on it, held away from her.'),
 'es_cuatro': ([M, ANA], 'The nutritionist in a bright kitchen facing camera, holding a round loaf of dark wholegrain bread in her right hand and a bag of brown rice in her left hand, a white baguette and a bag of white rice on the counter.'),
 'es_modesto': ([M, ANA], 'Medium shot of the nutritionist in her office facing camera, making a small "a little bit" gesture with thumb and index finger almost touching, eyebrows raised, honest half smile.'),
 'es_cinco': ([M, ANA], 'The nutritionist walking briskly in a sunny park path in white sneakers, swinging her arms, seen from the side three-quarter, happy, trees and a bench behind.'),
 'es_sale': ([M], 'The same office seen from the desk: the patient at the open office door, waving goodbye happily, holding her big tan handbag, convinced; the plain tub of green powder sticks out of the waste paper bin next to the desk.'),
 'es_movil': ([M, ANA], 'The nutritionist at home on her sofa in the evening, reading a message on her phone held at chest height, eyebrows raised, surprised.'),
 'br_super': ([M], 'Supermarket refrigerated aisle: the patient proudly holds up with both hands a luxurious golden kefir bottle with sparkles and a fancy blank golden label, eyes shining, delighted.'),
 'br_precios': ([M], 'Close-up of a supermarket fridge shelf: on the left a luxurious golden kefir bottle with sparkles and a blank golden label, on the right a plain simple white kefir bottle with a blank label. Under each one a BLANK white price tag on the shelf edge.'),
 'es_final': ([M, ANA], 'Medium shot of the nutritionist at her desk in her office, holding her phone in one hand, looking at camera with a resigned half smile and raised eyebrows, the other hand open palm up.'),
}
def req(i, n):
    refs, p = E[n]
    return {'index': i, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'resolution': '2k', 'use_unlim': False, 'use_case': 'illustration',
            'medias': [{'value': r, 'role': 'image_references'} for r in refs], 'prompt': EST + p + FIN}}
nombres = sys.argv[1].split(',')
print(json.dumps([req(int(sys.argv[2]) + k, n) for k, n in enumerate(nombres)], ensure_ascii=False))
