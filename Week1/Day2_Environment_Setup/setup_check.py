import platform, shutil, subprocess, sys
print("Python:", sys.version.split()[0])
print("OS:", platform.platform())
git = shutil.which("git")
if git:
    r = subprocess.run(["git", "--version"], capture_output=True, text=True)
    print(r.stdout.strip())
else:
    print("Git not found; install Git and reopen the terminal.")
