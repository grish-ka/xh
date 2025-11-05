import os

# --- Status Codes for the Shell ---
# These tell the main loop what to do
STATUS_OK = 0  # Command ran successfully, continue loop
STATUS_EXIT = 1  # User typed 'exit', stop loop
STATUS_ERROR = 2  # Command had an error


# --- Built-in Functions ---
# Each function takes 'args' (a list of strings) and returns a status code.

def xh_exit(args):
    """
    Signals the shell to exit.
    Usage: exit [code]
    """
    # We don't do anything here, just tell the main loop to exit.
    # A real shell would use args[1] as the exit code.
    return STATUS_EXIT


def xh_cd(args):
    """
    Changes the current working directory.
    Usage: cd [directory]
    """
    try:
        if len(args) == 1:
            # 'cd' with no arguments goes home
            target_dir = os.path.expanduser("~")
        else:
            target_dir = args[1]

        os.chdir(target_dir)
        return STATUS_OK

    except FileNotFoundError:
        print(f"xh: cd: no such file or directory: {target_dir}")
        return STATUS_ERROR
    except NotADirectoryError:
        print(f"xh: cd: not a directory: {target_dir}")
        return STATUS_ERROR
    except Exception as e:
        print(f"xh: cd: {e}")
        return STATUS_ERROR

def xh_ls(args):
    files = os.listdir(os.getcwd())
    for item in files:
        print(item)
def xh_echo(args):
    """
    Prints arguments to standard output.
    Usage: echo [string ...]
    """
    # Join all arguments after "echo" with a space and print them
    print(" ".join(args[1:]))
    return STATUS_OK


def xh_pwd(args):
    """
    Prints the current working directory.
    Usage: pwd
    """
    try:
        print(os.getcwd())
        return STATUS_OK
    except Exception as e:
        print(f"xh: pwd: {e}")
        return STATUS_ERROR


def xh_true(args):
    """
    Does nothing, successfully.
    Usage: true
    """
    return STATUS_OK  # In a real shell, this sets exit code 0


def xh_false(args):
    """
    Does nothing, unsuccessfully.
    Usage: false
    """
    return STATUS_ERROR  # In a real shell, this sets exit code 1


def xh_type(args):
    """
    Indicates how a command would be interpreted.
    Usage: type [command]
    """
    if len(args) == 1:
        print("xh: type: missing arguments", file=os.sys.stderr)
        return STATUS_ERROR

    cmd_name = args[1]

    if cmd_name in BUILTINS:
        print(f"{cmd_name} is a shell built-in")
    else:
        # A full implementation would search $PATH here.
        # For now, we just check built-ins.
        print(f"{cmd_name}: not found")

    return STATUS_OK


# --- Built-in Dictionary ---
# This maps command strings to the functions that implement them.
# The main 'shell.py' file will use this.
BUILTINS = {
    'exit': xh_exit,
    'quit': xh_exit,
    'cd': xh_cd,
    'echo': xh_echo,
    'pwd': xh_pwd,
    'true': xh_true,
    'false': xh_false,
    'type': xh_type,
    'ls': xh_ls,
}
