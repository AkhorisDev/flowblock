from core.flowchart import Flowchart
from core.base import Status
from core.commands.user_input_command import UserInputCommand
from core.commands.wait_command import WaitCommand

flow = Flowchart(data={})

flow.add_step("START_PROCESS", UserInputCommand(), {
    Status.SUCCESS: "WAIT_FOR_USER_INPUT"
})

flow.add_step("WAIT_FOR_USER_INPUT", WaitCommand(), {
    Status.SUCCESS: "END_PROCESS"
})

flow.run("START_PROCESS")