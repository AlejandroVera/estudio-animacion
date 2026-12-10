# La entrevistadora de recursos humanos (personaje secundario)

- Persona normal, mismo trazo que el agente y la nutri: melena castaña oscura, sonrisa corporativa, americana azul
  marino, blusa blanca, acreditación colgada, pantalón gris, bailarinas negras y carpeta con un currículum.
  Referencia: `referencia.jpg` (Higgsfield job `1025935b-c849-4f59-a79d-e905a25c97ee`, propuesta 1 de `propuestas/`,
  elegida por Alejandro).
- **Voz: Carolina Ruiz** (ElevenLabs `h2cd3gvcqTp3m65Dysk7`, natural y de andar por casa), elegida por Alejandro tras descartar Azu M (`4v1uoUi065MedHZMinXC`) por «muy artificial».

## Repertorio (igual que el agente; Higgsfield Nano Banana 2, ~178 imágenes; ids en `ids.txt`)
- `posturas/` + `expresivo/` (manifest): reposo, habla, senala, presenta, pulgar, carpeta, cruzado, niega, piensa,
  sorpresa, apunta, risa, movil, cada una con su `~b` (boca abierta). Preparadas SIN `huecos_secundario` (le borraba
  la blusa blanca y los papeles).
- `inventario/cuerpos/` + `inventario.json`: 47 cuerpos (`p_*` de pie, `s_*` sentada, `t_duerme`) con su `~b` (menos
  `p_tapa_boca` y `t_duerme`). Procesado con `inventario_secundario.py … --cabezon --ropa_blanca`; calendario, gráfica y
  cartel en `CON_BLANCO`.
- `caras/`: `base.webp`, 20 complementos (`capas/`, `capas.json`; `capas_nutri.py … 1030 1050 420`) y 16 expresiones
  exageradas con `~b` (`expresiones/`; `caras_nutri.py … 780 1280 1170 1440 1030 1000 420 520`). La capa de la
  bombilla se limpió a mano (la edición movió el pelo).
- Los crudos y ediciones no se suben (pesan ~300 MB); se rehacen desde los ids.
