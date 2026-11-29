# 10. Vérifier un skin

**Tools → Check Skin Against Image...** lit tout le skin (fichier principal et includes, avec les modifications non enregistrées) et liste ce que l'image choisie n'acceptera pas. Il ne modifie rien.

## Lire la liste

| Type | Signification | Que faire |
| --- | --- | --- |
| **Error** | Un renderer ou converter qui n'existe pas dans l'image : le screen ne s'ouvrira pas | Corrigez-le, sauf si un plugin l'installe |
| **Warning** | Un attribut que l'image ne connaît pas : il peut être ignoré ou bloquer le screen | Regardez-le : souvent une faute de frappe ou un attribut d'une autre image |
| **Hint** | Un ancien nom d'attribut, ou des couleurs écrites à la main | Nettoyage facultatif |

- **Double-cliquez** sur une ligne (ou **Go to element**) pour sélectionner cet élément dans l'arbre et le designer.
- La fenêtre reste ouverte pendant que vous corrigez le skin ; relancez la vérification ensuite.
- **Copy list** copie toute la liste en texte.
- Survolez une ligne pour lire le message complet.

Les conseils sont regroupés : « *'alphatest' is an old name: use 'alphaTest'* » apparaît une fois par fichier, avec le nombre.

## Composants du skin

Beaucoup de skins installent leurs **propres** renderers et converters, par exemple Aglare (`AglarePosterX`, `AglareServName2`...). Ils ne sont pas dans le catalogue de l'image, donc la vérification les signalerait comme manquants. Indiquez à OSD où ils sont :

1. Dans la fenêtre de vérification, appuyez sur **Skin components...**.
2. Ajoutez un ou plusieurs dossiers :
    - **Add folder...** : le paquet du skin (`enigma2-plugin-skins-aglare`), son dossier `usr\lib\enigma2\python\Components`, ou directement `Converter` / `Renderer`. OSD trouve le bon dossier.
    - **Download from the box** : copie `Components/Converter` et `Components/Renderer` depuis le récepteur avec les réglages FTP d'OSD. La copie va dans le dossier `skin_components` d'OSD, jamais dans le skin.
3. La vérification se relance.

Les dossiers sont mémorisés par skin et utilisés ensemble : par exemple la copie du récepteur plus le paquet du skin plus le paquet d'un plugin. Les composants du skin sont aussi proposés par l'autocomplétion, et les attributs lus par leurs renderers ne donnent plus d'avertissements.

### Exemple : Aglare sur openATV

| Situation | Erreurs | Avertissements |
| --- | --- | --- |
| Sans composants du skin | 357 | 357 |
| Avec la copie du récepteur | 45 | 322 |
| Plus le paquet Aglare | 21 | 322 |

Les 21 erreurs restantes viennent de plugins (`BP_PKT`, `FNCpuUge`, `EGPosterVod`...) : si ces plugins ne sont pas installés, ces screens ne s'ouvriront vraiment pas.
