# BetterLinks

Un bot Discord léger en Python conçu pour simplifier le partage de liens dans un serveur en corrigeant automatiquement l’affichage de certains liens (comme X/Twitter ou TikTok) et en renvoyant des versions plus pratiques à consulter.

## Ce que fait le bot
- Détecte automatiquement certains liens partagés dans les messages d’un salon Discord.
- Propose une alternative mieux adaptée (`vxtwitter.com` ou `tnktok.com`) afin d’améliorer l’aperçu directement dans Discord.
- Fonctionne de manière discrète et réactive sans alourdir la conversation.

## Stack technique
- **Langage :** Python
- **Bibliothèque :** `discord.py`
- **Configuration :** variables d’environnement (`.env`)

## Installation et lancement
1. Cloner le dépôt :
   ```bash
   git clone <url-du-repo>
   cd <nom-du-repo>