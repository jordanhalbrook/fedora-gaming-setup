import subprocess
def enable_rpmfusion():
    print("Enabling RPM Fusion repositories.")
    try:
        subprocess.run("sudo dnf install https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm", shell=True, check=True)
    except subprocess.CalledProcessError:
        print("RPM Fusion failed to enable.")
    else:
        print("RPM Fusion has been enabled.")
