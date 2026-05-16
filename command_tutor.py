#!/usr/bin/env python3

GREEN = "\033[1;32m"
RED = "\033[1;31m"
YELLOW = "\033[1;33m"
BLUE = "\033[1;34m"
RESET = "\033[0m"


def show_title():
    print("========================================")
    print("        Linux Basic Command Tutor")
    print("========================================")


def show_menu():
    print("\n1. Learn Linux Commands")
    print("2. Take Command Quiz")
    print("3. Exit")


def learn_commands():
    commands = {
        "whoami": "Shows the current logged-in user.",
        "cd": "Changes the current directory.",
        "ls": "Lists files and directories.",
        "ls -l": "Shows detailed file information.",
        "ls -a": "Shows hidden files.",
        "clear": "Clears the terminal screen.",
        "man": "Shows the manual page for a command.",
        "locate": "Searches the operating system for files.",
        "whereis": "Shows where a command binary is stored.",
        "echo": "Prints text on the screen.",
        "find": "Searches for files using name, size, owner, or time.",
        "cat": "Displays file contents or creates small files.",
        "touch": "Creates an empty file.",
        "mkdir": "Creates a new directory.",
        "mkdir -p": "Creates nested directories.",
        "cp": "Copies files or directories.",
        "sudo": "Runs a command with root privileges.",
        "wc": "Counts lines, words, and characters.",
        "wc -l": "Counts only the number of lines.",
        "ps": "Shows running processes.",
        "ps -e": "Shows all running processes.",
        "ps aux": "Shows all running processes with details.",
        "top": "Shows processes using the most resources.",
        "adduser": "Adds a new user.",
        "deluser": "Deletes a user.",
        "su": "Switches to another user.",
        "history": "Shows previously typed commands.",
        "pipe |": "Sends output of one command as input to another command.",
        "pgrep": "Searches for a running process by name.",
        "sort": "Sorts lines of text.",
        "sort -r": "Sorts text in reverse order.",
        "sort -n": "Sorts numbers.",
        "sort -u": "Sorts and removes duplicates.",
        "rev": "Reverses characters in each line.",
        "uniq": "Removes duplicate lines when they are next to each other.",
        "grep": "Searches for text inside files.",
        "grep ^": "Searches for lines starting with a pattern.",
        "grep $": "Searches for lines ending with a pattern.",
        "sed": "Searches and replaces text.",
        "awk": "Prints or extracts fields from text.",
        "cut": "Cuts text based on a delimiter.",
        "chmod": "Changes file permissions.",
        "at": "Schedules a command to run once later.",
        "cron": "Schedules repeated tasks.",
        "sleep": "Pauses a command or script for a specific time.",
        "apt-get install": "Installs a package.",
        "apt-get remove": "Removes a package.",
        "apt-get update": "Updates the package list.",
        "apt-get upgrade": "Upgrades installed packages.",
        "ifconfig": "Shows IP address and network interface information.",
        "ip route": "Shows routing information.",
        "ping": "Tests network connectivity.",
        "nslookup": "Checks domain name resolution.",
        "reboot": "Restarts the Linux machine.",
        "shutdown": "Turns off the Linux machine.",
        "mount": "Attaches a device filesystem to a directory.",
        "umount": "Unmounts a mounted device.",
        "systemctl start": "Starts a service.",
        "systemctl stop": "Stops a service.",
        "systemctl status": "Checks service status.",
        "ufw enable": "Enables the firewall.",
        "ufw disable": "Disables the firewall.",
        "ufw allow": "Allows a port or service.",
        "ufw deny": "Denies a port.",
        "tar -czvf": "Creates a compressed archive.",
        "tar -xzvf": "Extracts a compressed archive."
    }

    print("\n" + BLUE + "===== Learn Linux Commands =====" + RESET)

    for command, explanation in commands.items():
        print(GREEN + command + RESET + " : " + explanation)

    input("\nPress Enter to return to menu...")


def take_quiz():
    questions = [
        ["Which command shows the current logged-in user?", "whoami", "ls", "mkdir", "ps", "1"],
        ["Which command changes directory?", "cat", "cd", "touch", "grep", "2"],
        ["Which command lists files and directories?", "cat", "ls", "touch", "chmod", "2"],
        ["Which option shows hidden files?", "ls -a", "ls -l", "wc -l", "ps -e", "1"],
        ["Which command clears the terminal?", "clear", "cat", "sort", "find", "1"],
        ["Which command opens the manual page?", "man", "echo", "top", "su", "1"],
        ["Which command prints text on screen?", "echo", "chmod", "deluser", "mount", "1"],
        ["Which command creates an empty file?", "mkdir", "touch", "grep", "sort", "2"],
        ["Which command creates a directory?", "mkdir", "cat", "ps", "wc", "1"],
        ["Which command displays file contents?", "chmod", "cat", "top", "find", "2"],
        ["Which command counts lines, words, and characters?", "wc", "su", "rev", "tar", "1"],
        ["Which command shows running processes?", "ps", "mkdir", "touch", "echo", "1"],
        ["Which command shows the most resource-using processes?", "top", "cut", "uniq", "sleep", "1"],
        ["Which command adds a new user?", "adduser", "deluser", "chmod", "grep", "1"],
        ["Which command deletes a user?", "su", "deluser", "sort", "ping", "2"],
        ["Which command switches user?", "su", "wc", "cat", "tar", "1"],
        ["Which command shows previous commands typed?", "history", "ping", "tar", "ifconfig", "1"],
        ["Which symbol is used for piping?", "|", ">", "$", "&", "1"],
        ["Which command searches for a running process by name?", "pgrep", "mkdir", "cut", "sleep", "1"],
        ["Which command sorts lines of text?", "sort", "rev", "cat", "echo", "1"],
        ["Which command reverses characters in each line?", "rev", "uniq", "find", "sudo", "1"],
        ["Which command removes repeated lines next to each other?", "uniq", "top", "cd", "mount", "1"],
        ["Which command searches text inside a file?", "grep", "echo", "cd", "clear", "1"],
        ["Which command replaces text in a file or stream?", "sed", "ps", "touch", "whoami", "1"],
        ["Which command extracts fields from text?", "awk", "reboot", "history", "top", "1"],
        ["Which command cuts text using a delimiter?", "cut", "ping", "ls", "man", "1"],
        ["Which command changes file permissions?", "chmod", "whoami", "sort", "uniq", "1"],
        ["Which command pauses a script?", "sleep", "cat", "mkdir", "whereis", "1"],
        ["Which command installs a package?", "apt-get install", "apt-get remove", "deluser", "wc", "1"],
        ["Which command updates the package list?", "apt-get update", "apt-get upgrade", "ps aux", "sort -r", "1"],
        ["Which command shows IP address information?", "ifconfig", "rev", "cut", "touch", "1"],
        ["Which command tests network connectivity?", "ping", "wc", "cat", "touch", "1"],
        ["Which command checks domain resolution?", "nslookup", "mkdir", "su", "echo", "1"],
        ["Which command restarts the machine?", "reboot", "cat", "chmod", "grep", "1"],
        ["Which command mounts a device?", "mount", "history", "sort", "awk", "1"],
        ["Which command checks service status?", "systemctl status", "systemctl stop", "mkdir -p", "wc -l", "1"],
        ["Which command enables firewall?", "ufw enable", "ufw deny", "tar -xzvf", "grep ^", "1"],
        ["Which command allows a firewall port?", "ufw allow", "ufw disable", "su", "top", "1"],
        ["Which tar option creates a compressed archive?", "tar -czvf", "tar -xzvf", "ps -e", "sort -n", "1"],
        ["Which tar option extracts a compressed archive?", "tar -xzvf", "tar -czvf", "ifconfig", "locate", "1"]
    ]

    score = 0

    print("\n" + BLUE + "===== Linux Command Quiz =====" + RESET)

    for q in questions:
        print("\n" + q[0])
        print("1.", q[1])
        print("2.", q[2])
        print("3.", q[3])
        print("4.", q[4])

        answer = input("Enter your answer number: ")

        if answer == q[5]:
            print(GREEN + "Correct!" + RESET)
            score = score + 1
        else:
            print(RED + "Wrong answer." + RESET)

    print("\n" + YELLOW + "===== Quiz Completed =====" + RESET)
    print("Your score is", score, "out of", len(questions))

    if score >= 35:
        print(GREEN + "Excellent work!" + RESET)
    elif score >= 25:
        print(YELLOW + "Good job. Keep practicing." + RESET)
    else:
        print(RED + "Review the learning section and try again." + RESET)

    input("\nPress Enter to return to menu...")


while True:
    show_title()
    show_menu()

    choice = input("\nChoose an option: ")

    if choice == "1":
        learn_commands()
    elif choice == "2":
        take_quiz()
    elif choice == "3":
        print("Thank you for using Linux Basic Command Tutor.")
        break
    else:
        print("Invalid choice. Please try again.")
