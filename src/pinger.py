# IMPORTANT: Always call stdout.channel.recv_exit_status() after exec_command()
# to block execution until the remote command fully completes.
# Skipping this causes race conditions and empty/partial output.

# Ask yourself these questions and answer them:
# What does the pinger need to know before it can do anything?
# What does the pinger produce when it's done?
# What happens if a robot is unreachable — does it crash, skip, or log the failure?
# Does it check one robot or many?

#Responsibilities:
# No, I think connecting to the robot should be separate from health check (I will check connection ack)
# No, there should be results irrespective of if system is healthy or not. that way, we always receive something.
# I will try again three times if timeout connection and print a message to check if system is up.

#Flow:
# System start --> Pinger tries to connect (y/n) if y, check system status (available/unavailable), State (Auto mode, manual mode, maintenance etc)
# --> if n, (check what happened)
# Results( robot name, IP, Status, State, timestamp) --> return all results
# End

#Row: Robot ID: (0001) Robot_name: (RawYaw), Status: Online, State: Auto mode (ready for task), Timestamp: 12/12/26 12:12CET

"""
Function check_robot_health (robot):
attempt: O
WHILE attempt < 3:
Try 0:
    Connect attempt:
        success?
            health check
                return results with status + state
        Fail?
            err message:
                if Timeout: attempt + 1
                    continue
                Auth error ("")
                    Return (auth_failed, no retry)
                Refused or rejected ("")
                    return (connection rejected, no retry)
                Unknown ("")
                    return (Error not known, try again later)

        :return results ( Quit after 3 attempts)
"""
def check_robot_health(robot: dict) -> dict:
    """
        Attempts to SSH into a robot and retrieve its health status.
        Retries up to 3 times on timeout. Returns a result dict in all cases.

        Args:
            robot (dict): Must contain id, name, ip, username, key_path

        Returns:
            dict: id, name, ip, status, state, error, timestamp
    """
    pass


