# 🤖 Agent IA de Revue de Code GitHub

## 1. Objectif du projet
Automatiser l'audit des Pull Requests (Python, Java, C/C++, JavaScript) sur trois axes :
- 🔒 **Sécurité** : Détection de failles (injections, fuites mémoire, secrets).
- ⚡ **Optimisation** : Amélioration de la complexité et du Clean Code.
- 🧪 **Tests** : Vérification de la présence de tests unitaires.

## 2. Architecture et Fonctionnement
```mermaid
## 2. Architecture et Fonctionnement
```mermaid
flowchart TD
    A["👨‍💻 Développeur<br/>Ouvre une Pull Request"] --> B["⚙️ GitHub Actions<br/>Déclenche le workflow"]
    B --> C["🐍 Script Python<br/>Extrait le git diff"]
    C --> D["🧠 API Gemini<br/>Analyse Sécurité, Optims & Tests"]
    D --> E["💬 GitHub PR<br/>Publie le rapport en commentaire"]
```

```
