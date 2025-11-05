import subprocess
import os
import sys
import shlex
import builtincmds  # <-- IMPORT YOUR NEW FILE
def main():
    print("Welcome to xh shell! Type 'exit' to quit.")
    # Add the ASCII logo
    logo = """
██╗  ██╗  ██╗  ██╗
╚██╗██╔╝  ██║  ██║
 ╚███╔╝   ████████
 ██╔██╗   ██╔══██║
██╔╝╚██╗  ██║  ██║
╚═╝  ╚═╝  ╚═╝  ╚═╝
   XH SHELL
"""
    print(logo)

    while True:
        try:
            # --- 1. READ ---
            cwd = os.getcwd()
            home_dir = os.path.expanduser("~")
            if cwd.startswith(home_dir):
                display_cwd = "~" + cwd[len(home_dir):]
            else:
                display_cwd = cwd

            prompt = f"xh:{display_cwd} $ "
            command_str = input(prompt)

            if not command_str:
                continue

            # --- 2. PARSE ---
            args = shlex.split(command_str)
            command_name = args[0]

            # --- 3. EVALUATE ---

            # --- First, check for built-in commands ---
            if command_name in builtincmds.BUILTINS:
                # Run the built-in command
                status = builtincmds.BUILTINS[command_name](args)

                # Check the status to see if we should exit
                if status == builtincmds.STATUS_EXIT:
                    print("Goodbye!")
                    break

                # If status is OK or ERROR, just loop again
                continue

            # --- If not a built-in, try as an external command ---
            try:
                subprocess.run(args, check=True)

            except FileNotFoundError:
                print(f"xh: command not found: {command_name}")
            except PermissionError:
                print(f"xh: permission denied: {command_name}")
            except Exception as e:
                print(f"xh: {command_name}: {e}")

        except EOFError:
            # Handle Ctrl+D (end of file) as a clean exit
            print("\nGoodbye!")
            break
        except KeyboardInterrupt:
            # Handle Ctrl+C (interrupt) and show a new prompt
            print()  # Move to a new line
            continue
        except Exception as e:
            # Catch any other unexpected errors
            print(f"xh: an unexpected error occurred: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()

