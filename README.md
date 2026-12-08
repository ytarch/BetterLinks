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
1. Cloner le dépôt et installer les dépendances :
   ```bash
   git clone <url-du-repo>
   cd <nom-du-repo>
   python -m venv myenv
   # Windows :
   myenv\Scripts\activate
   # Linux / macOS :
   source myenv/bin/activate

   pip install -r requirements.txt
   ```
2. Se connecter à Discord Developer Portal, créer une application/bot ("BetterLinks"), puis activer Message Content Intent dans l’onglet Bot afin que le bot puisse lire les messages.
3. Générer un Token (attention : le Token ne doit pas être divulgué et doit être ajouté dans un fichier .env pour garantir la sécurité)
   ```bash
   DISCORD_TOKEN=[VOTRE TOKEN ICI]
   ```
4. Ajouter le bot dans le serveur que vous souhaitez avec les droits Administrateur.
5. Lancer le bot.
   ```
   python bot.py
   ```
