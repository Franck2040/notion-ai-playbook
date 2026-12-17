# Notion AI Playbook (version française)

Un **skill et un guide de règles, libres d'accès, pour les IA qui travaillent dans Notion**. Il apprend à une IA à ranger un espace Notion proprement au lieu de faire du désordre : audit d'abord, plan, construction par petites étapes, tests, puis rapport honnête.

English: see [README.md](README.md).

## Le problème

Les IA connectées à Notion font souvent les mêmes erreurs : créer des pages que personne n'a demandées, copier les mêmes données à plusieurs endroits, mettre des emojis partout, ajouter des boutons qui ne font rien, écraser des pages qu'elles n'ont pas pu lire en entier, et dire « terminé » sans avoir testé.

Ce dépôt donne à l'IA une méthode claire et une liste d'erreurs à éviter, tirée de vraies sessions de travail.

## Démarrage rapide

1. Donne à ton IA le lien de ce dépôt, ou copie le prompt de [prompts/start-here.md](prompts/start-here.md) (version française incluse).
2. Dis ce que tu veux en une phrase (« voir mes tâches du jour et mes factures en retard sur une seule page »).
3. Relis le plan qu'elle propose avant qu'elle change quoi que ce soit.

Si ton IA a déjà fait du désordre, utilise le prompt « stop and repair » à la fin du même fichier : elle liste ce qu'elle a modifié, reconnaît ses erreurs et propose une réparation réversible.

## Contenu

Les fichiers de référence sont en anglais, car les IA les lisent très bien et cela rend le dépôt utilisable partout. Le skill dit à l'IA de répondre dans ta langue.

| Fichier | Rôle |
|---|---|
| `skills/notion-workspace-organizer/SKILL.md` | Le skill : cinq règles absolues et cinq étapes |
| `references/01-mistakes-to-avoid.md` | Les erreurs à éviter et quoi faire à la place |
| `references/02-information-architecture.md` | Une source de vérité, des vues liées, la page d'accueil, la migration sans perte |
| `references/03-visual-design.md` | Icônes, couleurs, couvertures, textes, mobile |
| `references/04-notion-mcp-field-notes.md` | Syntaxe actuelle du connecteur Notion, limites, pièges |
| `references/05-proof-and-reporting.md` | Vocabulaire honnête et rapport de livraison |
| `references/06-acceptance-tests.md` | Tests à réussir avant de dire « terminé » |
| `references/07-selling-templates.md` | Règles en plus pour les templates partagés ou vendus |
| `examples/chaos-to-cockpit.md` | Un exemple fictif complet, avant et après |

## Les cinq règles absolues, en bref

1. Ne rien détruire qu'on n'a pas inventorié.
2. Ne pas affirmer plus que ce qui a été prouvé (« enregistré », « configuré », « testé au clic » et « vérifié sur mobile » sont quatre choses différentes).
3. Pas de fausse interactivité : un texte « Nouvelle tâche » n'est pas un bouton.
4. Pas de faits inventés : ni statistiques, ni avis, ni fonctions Notion imaginaires.
5. Aucune donnée personnelle dans ce qui est public.

## Limites

C'est un guide, pas un template Notion à dupliquer. Notion évolue vite : le fichier `04` indique la date de sa dernière vérification. Si l'outil de l'IA dit autre chose, c'est l'outil qui a raison, et une « issue » est bienvenue.

Aucune donnée personnelle n'est dans ce dépôt, et il ne faut pas en ajouter : lance `python3 scripts/privacy_check.py` avant toute contribution.

## Licence

MIT, voir [LICENSE](LICENSE).
