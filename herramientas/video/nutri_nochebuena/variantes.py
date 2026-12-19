"""Segundos dibujos (_b, _c) y bocas (_k) de «Nochebuena»: ediciones del dibujo base. Imprime los lotes de 12."""
import json
J = dict(l.split() for l in open('jobs.txt') if l.strip())
K = 'Keep EVERYTHING else exactly the same (same drawing, same framing, same people, same place, same head position). '
FIN = ' EXACTLY TWO arms and TWO hands per person. No text, no letters, no numbers.'
BOCA = 'Keep EVERYTHING exactly the same. Change ONLY {q} mouth: a SMALL open mouth as if talking, same place and same size as the current mouth, same mood.'
V = {
 'es_cena_b': ('es_cena', K + 'Change ONLY: her eyes now look down at her phone lying next to her plate, which vibrates with small vibration lines around it. Her mouth stays closed.'),
 'br_gamba_b': ('br_gamba', K + 'Change ONLY: below the prawn photo in the chat a SECOND photo has arrived: the very same single prawn on the same plate, photographed from the opposite side (flipped, the tail now points the other way).'),
 'es_sello_b': ('es_sello', K + 'Change ONLY her right arm and hand: she has just slammed the rubber stamp down onto the paper next to the prawn, with small impact lines and a big green check-mark ink stamp on the paper. Her left hand stays flat on the desk.'),
 'es_contesta_b': ('es_contesta', K + 'Change ONLY her arms: her LEFT hand holds the phone, her RIGHT hand makes a thumbs up next to her face. Closed-mouth smile.'),
 'es_lluvia_b': ('es_lluvia', K + 'Change ONLY: even more food photo thumbnails and notification bubbles burst out of the phone, and she holds the phone further away from her with both arms stretched, leaning back.'),
 'br_jamon_b': ('br_jamon', 'Same mugshot wall with the same height-chart lines and the same flash, same style. Change ONLY the ham leg: now it stands turned sideways, seen in PROFILE, like the second photo of a police mugshot. No text, no numbers.'),
 'br_langostino_b': ('br_langostino', K + 'Change ONLY: a yellow measuring tape now also lies stretched along the langostino, next to the coin. No numbers on the tape, just marks.'),
 'br_negra_b': ('br_negra', K + 'Change ONLY: she has turned the phone upside down and tilts her head, squinting even harder at the black photo.'),
 'br_senora_b': ('br_senora', K + 'Change ONLY: she brings the phone even closer to the tablecloth, her nose almost touching it, eyes narrowed.'),
 'es_mantel_b': ('es_mantel', K + 'Change ONLY: one eyebrow raised, and her RIGHT index finger points at the phone in her LEFT hand. Mouth closed.'),
 'br_polvoron_b': ('br_polvoron', K + 'Change ONLY his LEFT hand: it now holds TWO polvorones (one already bitten). His right hand still holds the phone near his mouth.'),
 'br_polvoron_c': ('br_polvoron', K + 'Change ONLY: crumbs all over his face and sweater and falling to the floor, he raises his LEFT hand open with an innocent face, eyes looking up, his RIGHT hand still holds the phone near his mouth. Mouth closed.'),
 'es_vale_b': ('es_vale', K + 'Change ONLY her face: eyes fully closed, a resigned little nod, mouth closed.'),
 'es_nada_b': ('es_nada', K + 'Change ONLY her free hand: she covers her eyes with it in a facepalm. Her other hand keeps the phone. Mouth closed.'),
 'es_chivato_b': ('es_chivato', K + 'Change ONLY her face: eyes wide open, both eyebrows up, shocked. Mouth closed.'),
 'br_cunado_b': ('br_cunado', K + 'Change ONLY: the woman in the red dress now grabs a THIRD canape from the tray with her free hand, and the moustached man gasps with wide eyes. His hands stay as they are.'),
 'es_mensaje_b': ('es_mensaje', K + 'Change ONLY her arms: she holds the phone up with her RIGHT hand next to her face, proud smile with closed mouth, her LEFT hand on the table.'),
 'br_silencio_b': ('br_silencio', K + 'Change ONLY the cricket: it is now jumping in the air above the phone, with little chirp lines.'),
 'es_apaga_b': ('es_apaga', K + 'Change ONLY her arms: the phone now lies face down on the table and she stretches both arms up happily, eyes closed, relieved closed-mouth smile.'),
 'es_turron_b': ('es_turron', K + 'Change ONLY her eyes: she freezes with the turron at her mouth and her eyes slide sideways towards the staring family.'),
 'es_mirada_b': ('es_mirada', K + 'Change ONLY: all four lean slightly forward over the table, eyes narrowed with suspicion.'),
 'es_tia_b': ('es_tia', K + 'Change ONLY: she tilts her head and raises one eyebrow even higher, and her pointing finger now points down towards the turron. Mouth closed.'),
 'es_final_b': ('es_final', K + 'Change ONLY her eyes: she rolls her eyes up, exasperated. Same turron in her hand. Mouth closed.'),
 # bocas
 'es_sello_k': ('es_sello', BOCA.format(q='her')), 'es_contesta_k': ('es_contesta', BOCA.format(q='her')),
 'es_lluvia_k': ('es_lluvia', BOCA.format(q='her')), 'es_mantel_k': ('es_mantel', BOCA.format(q='her')),
 'es_vale_k': ('es_vale', BOCA.format(q='her')), 'es_nada_k': ('es_nada', BOCA.format(q='her')),
 'es_chivato_k': ('es_chivato', BOCA.format(q='her')), 'es_mensaje_k': ('es_mensaje', BOCA.format(q='her')),
 'es_apaga_k': ('es_apaga', BOCA.format(q='her')), 'es_final_k': ('es_final', BOCA.format(q='her')),
 'br_senora_k': ('br_senora', BOCA.format(q='the old lady\'s')), 'br_polvoron_k': ('br_polvoron', BOCA.format(q='the man\'s')),
 'br_cunado_k': ('br_cunado', BOCA.format(q='the moustached man\'s')), 'es_tia_k': ('es_tia', BOCA.format(q='her')),
 'br_negra_k': ('br_negra', BOCA.format(q='her')),
}
if __name__ == '__main__':
    import sys
    items = list(V.items())
    out = []
    for i, (n, (base, p)) in enumerate(items):
        out.append({'index': 100 + i, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'resolution': '2k', 'use_unlim': False,
                    'use_case': 'illustration', 'medias': [{'value': J[base], 'role': 'image_references'}], 'prompt': p + ('' if n.endswith('_k') else FIN)}})
    k = int(sys.argv[1])
    print(json.dumps(out[k * 12:(k + 1) * 12], ensure_ascii=False))
    print(' '.join(f'{100+i}:{n}' for i, (n, _) in enumerate(items)), file=sys.stderr)
