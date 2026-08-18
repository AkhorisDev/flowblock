from core.base import FlowContext, BaseCommand, Status
from core.commands import *  # Importer toutes les commandes spécifiques qui ont été crées
class Flowchart:
    def __init__(self, data = {}): # attends les données à transiter pour l'injecter dans le contexte
        self.ctx = FlowContext(data)
        self.commands: dict[str, BaseCommand] = {}
        self.transitions: dict[str, dict[Status, str]] = {}

    def add_step(self, name: str, command: BaseCommand, transitions: dict[Status, str]):
        self.commands[name] = command
        self.transitions[name] = transitions
        return self

    def run(self, start_node: str):
        current_node = start_node

        while current_node in self.commands:
            print(f"--- [STEP] {current_node} ---")
            
            cmd = self.commands[current_node]
            # Exécution de la commande
            result_status = cmd.run(self.ctx)
            
            # Recherche de la destination suivante
            next_node = self.transitions.get(current_node, {}).get(result_status)

            if not next_node:
                print(f"Fin du flow ou transition manquante pour {result_status}")
                break
            
            current_node = next_node