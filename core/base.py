from abc import ABC, abstractmethod
from enum import IntEnum
from dataclasses import dataclass, field

"""Module de base pour les commandes et le contexte du flowchart."""

class Status(IntEnum):
    """Status de retour des commandes pour orienter le flowchart.
    On peut ajouter autant de status que nécessaire pour gérer les différentes branches du flow."""
    SUCCESS = 0
    FAILURE = 1
    RETRY = 2
    NOT_FOUND = 3
    # Exemple de status personnalisés pour un cas à titre de demonstration
    CHOSE_NOM = 4
    CHOSE_PRENOM = 5
    INVALID_INPUT = 6

@dataclass
class FlowContext:
    """Contexte partagé entre les commandes du flowchart."""
    data: dict = field(default_factory=dict)

class BaseCommand(ABC):
    """
    Interface parente pour toutes les commandes du système.
    
    MODELE DE DOCUMENTATION A REPRODUIRE :
    -------------------------------------
    ROLE : [Description courte de l'action, ex: Connecte l'utilisateur au site]
    
    CONTEXTE (INPUT) : 
        - ctx.data['key'] : [Description de la donnée attendue]
        
    CONTEXTE (OUTPUT) : 
        - ctx.data['key'] : [Description de la donnée injectée ou modifiée]

    STATUS DE SORTIE :
        - Status.SUCCESS : [Condition de succès, ex: Dashboard visible]
        - Status.FAILURE : [Condition d'échec, ex: Mauvais identifiants]
        - Status.RETRY   : [Condition de nouvel essai, ex: Timeout réseau]
    """
    @abstractmethod
    def run(self, ctx: FlowContext) -> Status:
        """Chaque commande doit implémenter cette méthode."""
        pass