# Audit catalogue · exemple fictif

Quatre produits dans le flux principal. Trois lignes sur six du flux complémentaire ont un identifiant exact dans le flux principal. Deux de ces trois lignes partagent le même identifiant.

| Ligne du flux complémentaire | Identifiant observé | Résultat | Action à vérifier |
| --- | --- | --- | --- |
| 3 | `sku-202` | Le principal contient `SKU-202` à la ligne 3 | Confirmer qu’il s’agit du même produit et reprendre la casse du principal. |
| 4 | `0007 ` | Le principal contient `0007` à la ligne 4 | Confirmer que l’espace final est accidentel. Conserver les zéros initiaux. |
| 5 | `SKU-404` | Absent du principal | Confirmer si ce produit doit être ajouté au principal ou retiré du complémentaire. |
| 6 et 7 | `SKU-505` | Doublon exact d’identifiant dans le complémentaire | Vérifier quelle étiquette doit être conservée. |

Exemple reproductible avec `python audit.py --demo`. Les suggestions s’appuient sur la colonne `id` des deux exports.
