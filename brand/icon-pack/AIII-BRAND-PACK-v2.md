# AIII — BRAND PACK v2 (logo « reprise fidèle »)

**Validé par Clément le 23/12/2026** : « la reprise fidèle est parfaite ».
Base : son idée **`Final_idea.png`** (détective + AIII superposé) ; déclinaison fidèle reconstruite en 1024 px à partir de ses assets (Sherlock + illustration), sans néon ni contour épais.

## 1. Choix retenu — « Fidèle »
- **AIII** : Arial Bold, gris clair **#D2D3D4**, contour fin **#2C2E30** (≈ 11 px à 1024), **sans glow**, sans blanc pur ; bbox ≈ 60 % de la largeur, centré à ≈ 49 % de la hauteur (sur le visage/le manteau), comme Final_idea.
- **Détective** : line art de `Sherlock_transparent.png`, traits gris **≈ #C4C6C8** (~ ton de l'exemple), **fond noir**, aucun néon.
- Variante « détective éclairci » disponible (`AIII-logo-fidele-detectif-clair-1024.png`) mais **non retenue** : la fidèle est validée.
- À bannir : glow cyan, contours épais, Segoe UI Black, blanc pur, couleurs vives — c'est ce qui faisait « cartoon ».

## 2. Fichiers livrés

| Fichier | Taille | SHA-256 (16) |
|---|---|---|
| `AIII-logo-fidele-1024.png` | 143288 o | `e01ac1ed43339428…` |
| `aiii-play-icon-512.png` | 61780 o | `cd7c33860d67e362…` |
| `aiii-feature-1024x500.png` | 100998 o | `9dc5f0bcb0b33fad…` |
| `aiii-adaptive-foreground-432.png` | 34462 o | `a37513b42ce30e8e…` |
| `aiii-adaptive-background-432.png` | 623 o | `0e29c33cc080cff3…` |
| `AIII-splash-landing-concept-1080x1920.png` | 217862 o | `cf909fcf70bf174a…` |
| `AIII-BRAND-PACK-v2-preview.png` | 269089 o | `11c299f55e9f13a4…` |

### Icônes
- **Play** : `aiii-play-icon-512.png` — 512×512, RGB opaque (≤ 1 Mo) ; remplace `play/aiii-play-icon-512-opaque.png` et `aiii-play-icon-512.png` (anciens archivés dans `archive-v1/`).
- **Launcher legacy** : `mipmap-{mdpi,hdpi,xhdpi,xxhdpi,xxxhdpi}-ic_launcher.png` (48, 72, 96, 144, 192) + `…_round.png` (masque circulaire).
- **Adaptive (Android 8+)** : `aiii-adaptive-foreground-432.png` (art 288 px centré sur 432 ; zone sûre 66 dp respectée) + `aiii-adaptive-background-432.png` (**#000000**) ; à déclarer dans `mipmap-anydpi-v26/ic_launcher.xml` (foreground/background). Aperçu masque cercle : `_preview-adaptive.png`.
  - Note : en adaptive, l'art est réduit (288/432) pour que le chapeau et AIII tiennent dans le masque circulaire ; les icônes legacy carrées restent plein cadre.

### Play feature
- `aiii-feature-1024x500.png` — 1024×500 RGB ; texte à gauche (« AIII · IA D'INVESTIGATION », « L'IA est le détective. », sous-titre, ligne de bénéfices, mention Bongola) ; logo fidèle à droite ; **aucun bouton/CTA** ; remplace `play/aiii-play-feature-1024x500.png`.

### Landing / splash (concept à intégrer)
- `AIII-splash-landing-concept-1080x1920.png` — proposition d'écran d'accueil : logo fidèle à la place du mot « AIII » néon, même tagline (« L'IA est le détective. »), même bouton **Go**, même avertissement 0.4.5. **Concept** : la mise en page finale (marges, tailles, insets) sera faite par phone dans la 1re build L3.

## 3. Ce qui est fait / pas encore
- **Fait** : maître 1024, icône Play, mipmaps carrés + ronds, adaptive foreground/background + aperçu, feature 1024×500, concept splash ; anciens assets play archivés ; copie `AIII/brand/` ; R2 `skills/_share/aiii/brand/v2-final/` et `skills/_share/aiii/play/` (icône + feature remplacées).
- **Pas encore** (normal) : intégration dans l'APK (**1re build L3**, après GO L3.1) — mipmaps + adaptive + landing ; mise à jour de la **page `/creation`** (logo base64 + `/now.json` `logo_sha256`) et du dépôt `aiii-platform/brand/` — **à faire quand Clément le demande** (la page est la « dated record » du nom/logo ; à décider) ; refonte du mockup/brand sheet v1 (optionnel).
- **Aucun code, aucun upload Play** maintenant.

## 4. Règles d'usage
- Ne pas recolorer, ni ajouter de glow, ni épaissir le contour ; ne pas inverser sur fond clair ; ne pas étirer.
- AIII reste lisible dès **24 px** (icône) ; le détective se lit bien à partir de **48–72 px**.
- Le maître 1024 est la source ; toujours redimensionner depuis lui.

*pc — 23/12/2026, d'après l'idée et la validation de Clément. Copie locale : `Investigation App/logo/aiii-logo-v2/`.*

## 5. Audit visuel tablette (23/12/2026) — OK (non bloquant)
- Play 512 RGB opaque `cd7c3386…` ; feature `9dc5f0bc…` (sans CTA) ; adaptive foreground `a37513b4…` + background `0e29c33c…` ; launcher 192 carré + round (coins alpha=0) ; maître `e01ac1ed…` ; splash `cf909fcf…`.
- **Adaptive** : le texte AIII est dans le cercle sûr 66 dp (rayon max 124,8 px < 132 px) ; les traits décoratifs du détective vont jusqu'à r≈203 px et sont rognés par les masques circulaires — **OK décoratif**. Option si l'on veut le détective entier en adaptatif : réduire l'art (ex. 240–252 px) au prix d'un AIII plus petit ; **non retenu** (on garde l'art 288 px).
- **Splash/landing** : le disclaimer « la recherche externe n'est pas activée dans cette version » est exact en L3.1/L3.2 ; **à remplacer quand L3.3 active la recherche** (sinon texte mensonger) — à traiter avec phone dans la build L3.3.
