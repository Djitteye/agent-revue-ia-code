# 🤖 Agent IA de Revue de Code GitHub

## 1. Objectif du projet
Automatiser l'audit des Pull Requests (Python, Java, C/C++, JavaScript) sur trois axes :
- 🔒 **Sécurité** : Détection de failles (injections, fuites mémoire, secrets).
- ⚡ **Optimisation** : Amélioration de la complexité et du Clean Code.
- 🧪 **Tests** : Vérification de la présence de tests unitaires.

## 2. Architecture et Fonctionnement
```mermaid
flowchart LR
    A[Développeur ouvre une PR] --> B[GitHub Actions déclenché]
    B --> C[Script Python extrait le git diff]
    C --> D[Envoi à l'API IA]
    D --> E[Publication du rapport en commentaire]
```
