# 🧩 FLOWBLOCK : Framework d'Orchestration Agnostique

> **Un moteur de workflow basé sur une Machine à États Finis (FSM)**
> *Séparer le technique du directionnel. Câbler des briques. Garder le contrôle.*

---

## 📖 Sommaire

- [Philosophie du projet](#-philosophie-du-projet)
- [Le paradigme : "Le câblage de briques"](#-le-paradigme--le-câblage-de-briques)
- [Règles d'or : Signal vs Contexte](#-règles-dor--signal-vs-contexte)
- [Architecture technique](#-architecture-technique)
- [Mode d'emploi : de l'idée à l'exécution](#-mode-demploi--de-lidée-à-lexécution)
- [Standard de documentation des commandes](#-standard-de-documentation-des-commandes)
- [Résumé des fichiers](#-résumé-des-fichiers)

---

## 🎯 Philosophie du projet

**FLOWBLOCK** est un moteur de workflow basé sur une **Machine à États Finis (FSM)**.

Sa mission est simple : **séparer l'exécution technique** (les briques) **de la logique directionnelle** (le plan de montage).

Le framework est **agnostique** : il ne dépend d'aucune bibliothèque tierce.
Vous injectez vos outils (driver browser, client API, base de données) directement dans le dictionnaire de contexte lors de l'initialisation.

---

## 🧱 Le paradigme : "Le câblage de briques"

| Principe | Description |
|----------|-------------|
| **🔒 ISOLATION** | Une commande ne sait jamais ce qui s'est passé avant, ni ce qui se passera après. Elle reçoit un contexte, fait son job, et crie un `Status`. |
| **🎲 DÉTERMINISME** | À un état donné et un signal donné, la suite est **100 % prévisible** car elle est écrite dans la table de transition. |
| **🔧 FLEXIBILITÉ** | On peut modifier tout le comportement d'un programme en changeant simplement le dictionnaire de transitions dans `app.py`. |

---

## 🏆 Règles d'or : Signal vs Contexte

Pour maintenir une architecture propre, il faut distinguer deux concepts fondamentaux :

### 📡 Le SIGNAL (`Status`) — *L'aiguillage*

> Répond à la question : **"Où va-t-on ?"**

On l'utilise pour **tout ce qui change le chemin** :
- ✅ Succès
- ❌ Échec
- 🔀 Choix

### 🎒 Le CONTEXTE (`ctx.data`) — *Le bagage*

> Répond à la question : **"De quoi a-t-on besoin ?"**

On l'utilise pour **transporter des données** :
- 🆔 IDs
- 💰 Prix
- 🌐 Drivers

---

## 🏗️ Architecture technique

| Composant | Rôle |
|-----------|------|
| **`Status`** *(base.py)* | Enumération centrale. Langage de communication entre les commandes et le Flowchart. |
| **`FlowContext`** *(base.py)* | Conteneur de données (`data`) persistant durant toute l'exécution. |
| **`BaseCommand`** *(base.py)* | Interface stricte garantissant que chaque bloc possède une méthode `.run(ctx)`. |
| **`Flowchart`** *(flowchart.py)* | Le cerveau 🧠. Il gère le contexte et itère sur les commandes via la table de transition. |

---

## 🚀 Mode d'emploi : de l'idée à l'exécution

### Étape 1 — 💉 Injection

```python
flow = Flowchart(data={"browser": driver})
```

### Étape 2 — 🔨 Création

Une classe héritant de `BaseCommand` avec la logique métier.

### Étape 3 — 🔌 Câblage

Ajout des steps et des transitions dans `app.py`.

### Étape 4 — 🔥 Mise à feu

```python
flow.run("NOM_ETAPE")
```

---

## 📝 Standard de documentation des commandes

Chaque commande **doit** comporter une docstring structurée :

```python
"""
ROLE : Ce que fait physiquement la brique.

CONTEXTE (INPUT) : Les clés nécessaires dans ctx.data pour fonctionner.

CONTEXTE (OUTPUT) : Les clés créées ou modifiées dans ctx.data.

STATUS DE SORTIE : Liste exhaustive des Status retournés et leur sens.
"""
```

---

## 📂 Résumé des fichiers

```
📦 flowblock/
├── 📁 core/
│   ├── 📄 base.py          → Interfaces et signaux (Status, FlowContext)
│   ├── 📄 flowchart.py     → Moteur de boucle et gestionnaire de transitions
│   └── 📁 commands/        → Vos briques métier (Login, Search, UserInput)
└── 📄 app.py               → Configuration du flow et point d'entrée
```

---

<div align="center">

**FLOWBLOCK** — *Câblez des briques. Gardez le contrôle.* 🧩

</div>
