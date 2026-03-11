import subprocess
def detect_gpu():
    vga_string = subprocess.run("lspci | grep VGA", shell=True, capture_output=True, text=True).stdout.lower()

    if 'virtio' in vga_string:
        return 'virtio'
    elif 'intel' in vga_string:
        return 'intel'
    elif 'nvidia' in vga_string:
        return 'nvidia'
    elif 'amd' in vga_string:
        return 'amd'
    else:
        return 'error'
