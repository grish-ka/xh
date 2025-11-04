#!/usr/bin/env python3

"""
xh_shell.py: A simple, custom-built terminal shell in Python.

This script implements a basic Read-Eval-Print Loop (REPL) that
can execute system commands.
"""

import os
import sys
import subprocess
import shlex


def main():
    """
    The main function for the xh shell.
██╗  ██╗  ██╗  ██╗
╚██╗██╔╝  ██║  ██║
 ╚███╔╝   ████████
 ██╔██╗   ██╔══██║
██╔╝╚██╗  ██║  ██║
╚═╝  ╚═╝  ╚═╝  ╚═╝

   XH SHELL
    """
    print(r"""██╗  ██╗  ██╗  ██╗
╚██╗██╔╝  ██║  ██║
 ╚███╔╝   ████████
 ██╔██╗   ██╔══██║
██╔╝╚██╗  ██║  ██║
╚═╝  ╚═╝  ╚═╝  ╚═╝

   XH SHELL""")
    print("Welcome to xh shell! Type 'exit' to quit.")

    while True:
        try:
            # --- 1. READ ---
            # Get the current working directory to display in the prompt
            # os.getcwd() gets the CWD (Current Working Directory)
            cwd = os.getcwd()

            # We can use os.path.basename to just get the last part of the
            # directory, or use os.path.expanduser to replace /home/user with ~
            # Let's use the tilde (~) for the home directory
            home_dir = os.path.expanduser("~")
            if cwd.startswith(home_dir):
                display_cwd = "~" + cwd[len(home_dir):]
            else:
                display_cwd = cwd

            # Define the custom prompt
            prompt = f"xh:{display_cwd} $ "

            # Read input from the user
            command_str = input(prompt)

            # If the user just hits Enter, loop again
            if not command_str:
                continue

            # --- 2. EVAL (Parse & Execute) ---

            # Parse the command string into a list of arguments.
            # shlex.split() is better than command_str.split() because
            # it correctly handles quotes, e.g., "echo 'hello world'"
            try:
                args = shlex.split(command_str)
            except ValueError as e:
                print(f"xh: error parsing command: {e}")
                continue

            # --- 3. HANDLE BUILT-IN COMMANDS ---
            # These are commands we must handle inside Python.

            if args[0] == "exit":
                # Exit the shell
                print("Goodbye!")
                break  # Break the while True loop

            elif args[0] == "cd":
                # Change Directory
                try:
                    # 'cd' with no arguments goes to the home directory
                    if len(args) == 1:
                        target_dir = os.path.expanduser("~")
                    else:
                        target_dir = args[1]

                    # Change the directory
                    os.chdir(target_dir)

                except FileNotFoundError:
                    print(f"xh: cd: no such file or directory: {target_dir}")
                except NotADirectoryError:
                    print(f"xh: cd: not a directory: {target_dir}")
                except PermissionError:
                    print(f"xh: cd: permission denied: {target_dir}")

                # After handling 'cd', we loop back to the start
                continue

            # --- 4. HANDLE EXTERNAL COMMANDS ---
            # If it's not a built-in, try to run it as an external program
            # (e.g., ls, pwd, echo, grep, etc.)

            try:
                # subprocess.run() is the modern way to run external commands.
                # It waits for the command to complete.
                subprocess.run(args, check=True)

            except FileNotFoundError:
                # This error means the command (e.g., 'lss') wasn't found
                print(f"xh: command not found: {args[0]}")
            except PermissionError:
                # This error means the user doesn't have rights to run it
                print(f"xh: permission denied: {args[0]}")
            except subprocess.CalledProcessError as e:
                # This handles commands that return a non-zero exit code
                # (which usually indicates an error in that program)
                print(f"xh: command '{args[0]}' failed with exit code {e.returncode}")

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nType 'exit' to quit.")  # Print on a new line
        except EOFError:
            # Handle Ctrl+D (End Of File)
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
