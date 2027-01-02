Scene 3D del sito (site/img/3d), costruite in codice con Blender (pacchetto Python `bpy` 4.4, Python 3.11, numpy<2, opencv).
Uso: `python sc.py <scena> <scala> <campioni>`, per esempio `python sc.py faq 1 32`. Scene: faq trans prop cont spac fase1..4 obiet brand propr proprv case esp.

Varianti della casa aperta: spac_giorno, spac_sera, spac_spenta; spac_anim1..6 fa i fotogrammi della stanza che cambia (python sc.py spac_anim4 .7 10 22), poi uniti in site/video/stN.mp4 (andata) e stN-i.mp4 (ritorno).
logo = il marchio in rilievo di Chi siamo (contorni in logo.json); scala = Scala dei Turchi per la partenza da Kleos.
conf.py = modelli del configuratore 3D (site/img/c3d, compressi con gltfpack -cc -kn -km -vp 14 -vn 8 -vc 8); il motore e' in tools/conf3d/src.js.

Foto Scala dei Turchi (site/img/f/scala-m.webp): Nicholas Ceglia, licenza Unsplash, https://unsplash.com/photos/8Oue4SytFo0
