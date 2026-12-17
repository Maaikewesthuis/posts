# TCS motion: video's uit code (0 credits)

Eén JSON-spec wordt een af verticaal filmpje (1080x1920, 30 fps) met stem, muziek, geluidseffecten en ondertiteling in beeld.

    python3 make.py specs/<naam>.json UIT.mp4                  # 0,5 tot 3 minuten per film
    python3 make.py specs/<naam>.json UIT.jpg --stills 0,2.5,6 # snel beelden controleren

Nieuw filmpje: kopieer de spec van de gekozen stijl, pas de tekst aan, bekijk stills en render pas daarna.
Nodig: node + playwright, ffmpeg, en `pip install --break-system-packages kokoro-onnx soundfile onnxruntime opencv-python-headless scipy`.

## Welke stijl waarvoor

| Stijl | Contentsoort | Marketingdoel | Geschikt voor |
|---|---|---|---|
| `kubus` | Leren | bereik, bewaren, gratis tool | kiezen en ordenen: waarden, sterke punten, prioriteiten |
| `lijstje` | Herkenning | delen | droge humor, POV, feestdagen, zondagavond |
| `adem` | Sfeer en rust | bewaren | korte oefeningen, aftellen, rust |
| `lijn` | Verdieping | bewaren, gezag | een model in 3 of 4 stappen, gesprekken, feedback |
| `sofia` | Gesprek | reacties | één vraag van Sofia, antwoord in één woord |
| `bronnen` | Achter de schermen | vertrouwen | onderzoek, werkwijze, principes |
| `werkboek` | Aanbod | verkoop | betaald werkboek openen en één oefening tonen |

## Regels

- Afwisselen: nooit twee keer achter elkaar dezelfde stijl, en maximaal één keer per week dezelfde. Wissel ook met de
  reels uit `tcs_social_render.py`. Wissel de kleur van het openingsbeeld.
- Logo: in beeld blokje + naam zonder tagline. Op het eindbeeld groot, met "EMPOWERING YOU" los en leesbaar eronder.
- Sofia in beeld betekent Sofia hoorbaar. Ze is in beeld in maximaal 1 op de 3 posts; haar stem zit in minstens 2 op de 3 video's.
- Stem: tijdelijk Kokoro (lokaal, gratis). Haar eigen stem (Sophia Grace, Magnific) gaat erin als `"voiceover": "bestand.mp3"`
  in de spec: één bestand met de `say`-zinnen in volgorde. Kost credits; volg het budget in het projectgeheugen.
- De titel staat volledig in beeld vanaf het eerste frame (dat wordt de omslag), binnen y 240-1680.
- Alleen winkelkleuren: cream, sand, cognac, brown. Inkt alleen voor tekst. Geen blauw, groen of zwarte vlakken.
- `werkboek` en andere beelden van betaalde werkboeken alleen als het betaalde product ook zo wordt genoemd.
- Nieuwe filmpjes gaan eerst ter goedkeuring naar de eigenaar, daarna pas in de wachtrij.
- Onderschrift: de link in de bio is vast (thecareer.store/collections/free-tools) en wisselt nooit per post. Noem daarom altijd de
  tool bij naam en thecareer.store, en schrijf hooguit "All our free tools are behind the link in our bio". Nooit doen alsof de bio
  naar één specifieke tool linkt.
- Geen AI-tekst in beeld; het AI-label wordt per platform gezet.

Three.js (MIT) staat lokaal, zie THREE-LICENSE. Muziek en geluid worden door `make.py` zelf gemaakt en zijn rechtenvrij.
