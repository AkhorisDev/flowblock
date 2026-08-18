from core.base import BaseCommand, Status, FlowContext
import time

class WaitCommand(BaseCommand):
    """
    ROLE : Attend que la page soit complètement chargée.

    CONTEXTE (INPUT) :
        - ctx.data['page'] : Instance Playwright Page.

    CONTEXTE (OUTPUT) :
        - Aucun.

    STATUS DE SORTIE :
        - Status.SUCCESS : Attente terminée.
    """

    def run(self, ctx: FlowContext) -> Status:
        try:
            page = ctx.data.get("page")
            if page:
                # Attend que le réseau soit inactif
                page.wait_for_load_state("networkidle", timeout=10000)
                time.sleep(2)  # Pause supplémentaire
            return Status.SUCCESS
        except Exception as e:
            ctx.data["error"] = f"Wait failed: {e}"
            return Status.SUCCESS  # Continue même en cas d'erreur