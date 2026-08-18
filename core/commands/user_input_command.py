from core.base import BaseCommand, FlowContext, Status

class UserInputCommand(BaseCommand):
    """
    ROLE : Interrompt le flux pour demander une saisie textuelle à l'utilisateur.
    
    CONTEXTE (INPUT) : 
        - Aucun (Saisie via console).
        
    CONTEXTE (OUTPUT) : 
        - Aucun (Le résultat est transmis uniquement via le Status).

    STATUS DE SORTIE :
        - Status.SUCCESS : L'utilisateur a cliqué sur 'Entrer'.
    """
    def run(self, ctx: FlowContext) -> Status:
        input("Cliquer sur 'Entrer' pour continuer...")
        return Status.SUCCESS