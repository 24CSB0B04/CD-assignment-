import subprocess

def compile_cpp_code(file_path):
    result = subprocess.run(
        ["g++", file_path],
        stderr=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True
    )

    if result.returncode == 0:
        return None
    else:
        return result.stderr.strip()
