import sys
import os
import site


def construct():
    print("prefix     :", sys.prefix)
    print("base_prefix:", sys.base_prefix)
    # Trueなら仮想環境内
    print("is_venv    :", sys.prefix != sys.base_prefix)

    if sys.prefix == sys.base_prefix:
        print("LABORATORY STATUS: You are working in the open")
        # print("Current Python: /usr/bin/python3.11")
        print(f"Current Python: {sys.executable}")
        # print("Virtual Environment: None detected")
        print("Virtual Environment: None detected")
        print("WARNING: You are in the global environment!")
    else:
        print("LABORATORY STATUS: The laboratory is sealed")
        # print("Current Python: /path/to/lab_env/bin/python")
        print(f"Current Python: {sys.executable}")
        # print("Virtual Environment: lab_env")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        # print("Environment Path: /path/to/lab_env")
        print(f"Environment Path: {sys.prefix}")

        print("Reagent installation path:")
        # print("/path/to/lab_env/lib/python3.11/site-packages")
        print(site.getsitepackages()[0])

    # print("LABORATORY STATUS: You are working in the open")
    # print("Current Python: /usr/bin/python3.11")
    # print("Virtual Environment: None detected")
    # print("WARNING: You are in the global environment!")
    # # $> python3 -m venv lab_env
    # # $> source lab_env/bin/activate
    # # (lab_env) $> python3 ex0/construct.py
    # print("LABORATORY STATUS: The laboratory is sealed")
    # print("Current Python: /path/to/lab_env/bin/python")
    # print("Virtual Environment: lab_env")
    # print("Environment Path: /path/to/lab_env")

    # print("Reagent installation path:")
    # print("/path/to/lab_env/lib/python3.11/site-packages")
    return


if __name__ == "__main__":
    construct()
