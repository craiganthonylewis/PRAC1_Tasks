Prac1 Applied Cryptography Tasks 1–5
Student ID: ST20317192
By Craig Lewis

Note:
- Deleting the .bmp files other than icecream.bmp will generate new ones upon running the task scripts.
- Sometimes there may be a delay if generating the .bmp files, just wait a few moments or try again.
- If you delete or the .pem or .srl or .csr files are missing from the project folder, task 3 will report missing files in terminal. Only the .bmp files generate if missing or deleted.

OS: Linux Ubuntu Seedlabs
IDE: PyCharm recommended or use terminal.

Set up and run instructions:

STEP1: Navigate to the directory of the project folder using the 'cd' command in terminal or open folder with PyCharm.

STEP2: Create a virtual environment.

Requirements.txt is a list of all the packages needed to run the tasks:
cffi
cryptography
kyber-py
pycparser

Install python 3.9 and update pip if you have not already:

1. sudo apt update
2. sudo apt install python3.9 python3.9-venv -y
3. python3.9 -m venv .venv
4. source .venv/bin/activate
5. pip install --upgrade pip
6. pip install -r requirements.txt

STEP3: Execute the tasks:

Use python3 'Task X.py' to run, replace X with relevant task number (1,2,3,4,5) e.g. python3 Task 1.py

Or use PyCharm's run green triangle button (shift + F10) to show outcome in Pycharm's built-in terminal.

If finished type deactivate to end .venv session or PyCharm's stop button.