
import shlex
import subprocess
from pathlib import Path

from langchain_core.tools import tool


@tool
def run_zsh(command: str) -> str:
    """
    Execute approved commands using Mac Zsh Terminal.

    Supports:
    - Create files anywhere the user specifies.
    - Create folders anywhere the user specifies.
    - Open Mac applications.
    - Open folders and websites.
    - Check system information.
    - Check Python version.
    - Speak messages.
    - List files and folders.
    """

    try:

        args = shlex.split(command)

        if not args:
            return "Error: Empty command."

        cmd = args[0]

     

        if cmd in {"touch", "mkdir"}:

            paths = args[1:]

            if not paths:
                return "Please provide a file or folder path."

            resolved_paths = []

            for item in paths:

               
                path = Path(item).expanduser().resolve()

                if cmd == "touch":

                    if path.exists():
                        return f"File already exists: {path}"

                  
                    if not path.parent.exists():

                        parent_result = subprocess.run(
                            [
                                "/bin/zsh",
                                "-c",
                                shlex.join([
                                    "mkdir",
                                    "-p",
                                    str(path.parent)
                                ])
                            ],
                            capture_output=True,
                            text=True,
                            timeout=15
                        )

                        if parent_result.returncode != 0:
                            return parent_result.stderr.strip()

                elif cmd == "mkdir":

                    if path.exists():
                        return f"Folder already exists: {path}"

                resolved_paths.append(str(path))

         
            if cmd == "mkdir":

                zsh_args = ["mkdir", "-p"] + resolved_paths

            else:

                zsh_args = ["touch"] + resolved_paths

            result = subprocess.run(
                [
                    "/bin/zsh",
                    "-c",
                    shlex.join(zsh_args)
                ],
                capture_output=True,
                text=True,
                timeout=15
            )


        elif cmd == "open":

            allowed_apps = {
                "Safari",
                "Finder",
                "Calculator",
                "Notes",
                "Calendar",
                "TextEdit",
                "Terminal",
                "Visual Studio Code"
            }

            if len(args) == 3 and args[1] == "-a":

                if args[2] not in allowed_apps:
                    return "Application not approved."

            elif len(args) != 2:

                return "Unsupported open command."

            result = subprocess.run(
                [
                    "/bin/zsh",
                    "-c",
                    shlex.join(args)
                ],
                capture_output=True,
                text=True,
                timeout=15
            )

      

        elif cmd in {
            "pwd",
            "date",
            "whoami",
            "uptime",
            "sw_vers",
            "uname"
        }:

            if len(args) != 1:
                return "Invalid arguments."

            result = subprocess.run(
                ["/bin/zsh", "-c", shlex.join(args)],
                capture_output=True,
                text=True,
                timeout=15
            )

       

        elif cmd == "python3":

            if args[1:] != ["--version"]:
                return "Only python3 --version is approved."

            result = subprocess.run(
                ["/bin/zsh", "-c", shlex.join(args)],
                capture_output=True,
                text=True,
                timeout=15
            )

        

        elif cmd == "say":

            if len(args) < 2:
                return "Please provide a message."

            result = subprocess.run(
                ["/bin/zsh", "-c", shlex.join(args)],
                capture_output=True,
                text=True,
                timeout=15
            )

       

        elif cmd == "ls":

            result = subprocess.run(
                ["/bin/zsh", "-c", shlex.join(args)],
                capture_output=True,
                text=True,
                timeout=15
            )

        else:

            return f"Command not approved: {cmd}"

       
        if result.returncode != 0:

            return f"Command failed: {result.stderr.strip()}"

        if cmd in {"touch", "mkdir"}:

            created_paths = []

            for path in resolved_paths:

                if Path(path).exists():
                    created_paths.append(path)
                else:
                    return f"Creation could not be verified: {path}"

            return (
                f"SUCCESS: {cmd} executed through Mac Zsh.\n"
                + "\n".join(created_paths)
            )

        return (
            result.stdout.strip()
            or result.stderr.strip()
            or "Command executed successfully."
        )

    except subprocess.TimeoutExpired:

        return "Error: Command timed out."

    except Exception as e:

        return f"Error: " + str(e)




tools = [
    run_zsh
]
