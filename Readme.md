FLOWBLOCK : FRAMEWORK D'ORCHESTRATION AGNOSTIQUE
PHILOSOPHIE DU PROJET

FLOWBLOCK est un moteur de workflow basé sur une Machine à États Finis (FSM).
Sa mission est de séparer l'exécution technique (les briques) de la logique
directionnelle (le plan de montage).

Le framework est "agnostique" : il ne dépend d'aucune bibliothèque tierce.
Vous injectez vos outils (driver browser, client API, base de données)
directement dans le dictionnaire de contexte lors de l'initialisation.

PARADIGME : "LE CÂBLAGE DE BRIQUES"

ISOLATION : Une commande ne sait jamais ce qui s'est passé avant, ni ce qui
se passera après. Elle reçoit un contexte, fait son job, et crie un Status.

DÉTERMINISME : À un état donné et un signal donné, la suite est 100%
prévisible car elle est écrite dans la table de transition.

FLEXIBILITÉ : On peut modifier tout le comportement d'un programme en
changeant simplement le dictionnaire de transitions dans app.py.

RÈGLES D'OR : SIGNAL VS CONTEXTE

Pour maintenir une architecture propre, il faut distinguer :

LE SIGNAL (Status) = L'AIGUILLAGE. Il répond à la question "Où va-t-on ?".
On l'utilise pour tout ce qui change le chemin (Succès, Échec, Choix).

LE CONTEXTE (ctx.data) = LE BAGAGE. Il répond à la question "De quoi a-t-on
besoin ?". On l'utilise pour transporter des données (IDs, Prix, Drivers).

ARCHITECTURE TECHNIQUE

Status (base.py) : Enumération centrale. Langage de communication entre
les commandes et le Flowchart.

FlowContext (base.py) : Conteneur de données (data) persistant durant
toute l'exécution.

BaseCommand (base.py) : Interface stricte garantissant que chaque bloc
possède une méthode .run(ctx).

Flowchart (flowchart.py) : Le cerveau. Il gère le contexte et itère sur
les commandes via la table de transition.

MODE D'EMPLOI : DE L'IDÉE À L'EXÉCUTION

ÉTAPE 1 : Injection (Ex: flow = Flowchart(data={"browser": driver}))
ÉTAPE 2 : Création (Classe héritant de BaseCommand avec logique métier).
ÉTAPE 3 : Câblage (Ajout des steps et des transitions dans app.py).
ÉTAPE 4 : Mise à feu (flow.run("NOM_ETAPE")).

STANDARD DE DOCUMENTATION DES COMMANDES

Chaque commande doit comporter une Docstring structurée :

ROLE : Ce que fait physiquement la brique.

CONTEXTE (INPUT) : Les clés nécessaires dans ctx.data pour fonctionner.

CONTEXTE (OUTPUT) : Les clés créées ou modifiées dans ctx.data.

STATUS DE SORTIE : Liste exhaustive des Status retournés et leur sens.

RÉSUMÉ DES FICHIERS

core/base.py      : Interfaces et signaux (Status, FlowContext).

core/flowchart.py : Moteur de boucle et gestionnaire de transitions.

core/commands/    : Vos briques métier (Login, Search, UserInput).

app.py            : Configuration du flow et point d'entrée.