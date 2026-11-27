# Audit de catalogues produits

Compare les identifiants d’un flux principal et d’un flux complémentaire. L’outil est destiné aux exports qui s’associent par la colonne `id`, comme le cas standard documenté par [Google Merchant Center](https://support.google.com/merchants/answer/14990942?hl=fr).

## Essayer la démo

Avec Python 3, depuis ce dossier.

```powershell
python audit.py --demo
```

Les données sont fictives. Le rapport indique trois lignes complémentaires sur six dont l’identifiant existe dans le flux principal. Il signale un identifiant dupliqué, deux rapprochements possibles dus à la casse ou aux espaces et un identifiant absent. Un rapprochement possible reste une suggestion à vérifier.

[Lire l’exemple de rapport](demo-report.md).

## Vérifier ses fichiers

```powershell
python audit.py principal.csv complementaire.csv
python audit.py principal.tsv complementaire.tsv --delimiter tab
```

Pour un séparateur point-virgule, utiliser `--delimiter semicolon`. Les deux fichiers utilisent le même séparateur, un encodage UTF-8 et une colonne `id` sans alias. Les numéros du rapport indiquent la première ligne physique de chaque enregistrement. Les zéros initiaux des identifiants sont conservés.

L’audit lit les fichiers en local et affiche le rapport JSON. Il vérifie uniquement la correspondance des identifiants et la structure des lignes. La colonne de rapprochement doit être `id` dans les deux exports. Le compteur de correspondances indique la présence exacte d’un identifiant, même si cet identifiant est signalé comme dupliqué. Vérifier les autres attributs et l’état des produits dans Merchant Center.


## Demander un audit accompagné

Forfait pilote proposé à **59 €** pour deux exports au format convenu. Le rapport indique les lignes à vérifier et l’action proposée pour chaque écart. Le périmètre et le délai sont confirmés à partir d’un petit échantillon anonymisé.

Pour prendre contact, [ouvre une demande sur GitHub](https://github.com/achillou1501-spec/catalog-feed-audit/issues) en indiquant le type d’erreur, le format des exports et le nombre approximatif de lignes. Garde les exports et les identifiants réels hors du ticket public.
