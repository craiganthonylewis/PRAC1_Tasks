Prac1 Applied Cryptography Tasks 1–5
Student ID: ST20317192
By Craig Lewis

Note: Deleting the .pem, .srl, .bmp files other than icecream.bmp will generate new ones upon running the task scripts.

Set up and Run Instructions:

Make sure everything is up to date pip and python.
My Seedlabs has the python environnment as .venv[3.9.5]

Requirements.txt:

cffi
cryptography
kyber-py
pycparser

OS: Linux Ubuntu Seedlabs
IDE: Pycharm recommended or use terminal.

Update pip and install python 3.9 if you have not already:

1. sudo apt update
2. sudo apt install python3.9 python3.9-venv -y
3. python3.9 -m venv .venv
4. pip install --upgrade pip
5. pip install -r requirements.txt

requirements.txt is a list of all the packages needed to run the tasks:

cffi
cryptography
kyber-py
pycparser

Open project folder with PyCharm or Terminal.

If using terminal, move directory of folder to desktop for example and navigate to the projects directory with 'cd' command.

Use python3 'Task X.py' to run, replace X with relevant task number (1,2,3,4,5).

or use pycharm's run green triangle button (shift + F10) to show outcome in Pycharm's built-in terminal.

if finished type deactivate to end session or Pycharm's stop button.