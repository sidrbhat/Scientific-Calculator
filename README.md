# Scientific-Calculator
A feature-rich scientific calculator built using Python and PySide6, with graph plotting, complex number calculations, phasor diagrams and multiple themes.

# Made-By
```
Siddharth Rohith Bhat (sidrbhat)
```
# Contributed-By
```
Skandesh S (Skandesh2008)
```

# Screenshots

<table>
  <tr>
    <td align="center"><img src="assets/1.1.png" width="270" alt="Main Calculator - Light"/><br><sub><b>Light Theme,</b></sub></td>
    <td align="center"><img src="assets/1.2.png" width="270" alt="Main Calculator - Nord"/><br><sub><b>Nord Theme,</b></sub></td>
    <td align="center"><img src="assets/1.3.png" width="270" alt="Main Calculator - Ocean"/><br><sub><b>Ocean Theme , and MANY MORE ! </b></sub></td>
  </tr>
  <tr>
    <td align="center"><img src="assets/4.png" width="270" alt="Calculus Toolkit"/><br><sub><b>Calculus Toolkit</b></sub></td>
    <td align="center"><img src="assets/3.png" width="270" alt="Complex & Phasor Diagram"/><br><sub><b>Complex & Phasor Diagram</b></sub></td>
    <td align="center"><img src="assets/2.png" width="270" alt="2D Function Graphing"/><br><sub><b>2D Function Graphing</b></sub></td>
  </tr>
</table>

# Link -- Online Version of Our Scientific Calculator 
### https://sigma-scientific-calculator.vercel.app/

---

# How to Run Scientific Calculator locally on Your PC

A simple, step-by-step guide to downloading and running the **Scientific Calculator** on your computer—no coding experience required.
## Step 1: Install Python (If You Don't Have It)
1. Go to the official Python website: [python.org/downloads](https://www.python.org/downloads/)
2. Click the yellow **Download Python** button.
3. Run the downloaded installer.
4. **IMPORTANT:** On the first screen of the installer, check the box at the bottom that says **"Add python.exe to PATH"**, then click **Install Now**.
## Step 2: Download the Project from GitHub
1. Open the [Scientific-Calculator GitHub page](https://github.com/sidrbhat/Scientific-Calculator).
2. Click the green **`<> Code`** button near the top right of the file list.
3. Click **Download ZIP**.
4. Find the downloaded `Scientific-Calculator-main.zip` file in your **Downloads** folder.
5. Right-click the ZIP file and select **Extract All...** (Windows) or double-click it (Mac) to unzip it into a normal folder.
## Step 3: Open the Folder in Your Terminal
### On Windows:
1. Open the extracted `Scientific-Calculator-main` folder so you can see files like `main.py` and `requirements.txt`.
2. Click the address bar at the top of the File Explorer window, type `cmd`, and press **Enter**. Or you can Shift + Right Click inside the broswer ( ensuring no files are selected ) and then choose "open folder in terminal" 
   *(A black terminal window will open already pointing to your project folder.)*
### On Mac:
1. Open **Terminal** (press `Cmd + Space`, type `Terminal`, and press **Enter**).
2. Type `cd ` (with a space after it), drag the extracted `Scientific-Calculator-main` folder into the Terminal window, and press **Enter**.
## Step 4: Set Up a Virtual Environment (Recommended)
A virtual environment keeps this app's packages separate from the rest of your PC so nothing conflicts.
1. Run this command to create the environment:
   ```bash
   python -m venv venv
   ```
2. Activate the environment:
   * **On Windows (Command Prompt):**
   ```bash
   venv\Scripts\activate
   ```
   * **On Windows (PowerShell):**
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   * **On Mac / Linux:**
   ```bash
   source venv/bin/activate
   ```
   *(You will know it worked when you see `(venv)` appear at the start of your command line.)*
## Step 5: Install Required Packages
This app needs `PySide6` and a few helper libraries listed in `requirements.txt`. Run this exact command:
```bash
python -m pip install -r requirements.txt
```
> **Why `python -m pip`?** On many Windows PCs, security policies block `pip.exe` from running directly. Running it through `python -m pip` avoids that error completely.
Wait until the installation finishes and returns you to the prompt.
This may take several minutes Depending on What python packages and libraries are installed
## Step 6: Launch the Calculator
Start the application by running:
```bash
python main.py
```
The **Scientific Calculator** window should pop up on your screen!
---
## Running It Again Later
Whenever you want to open the calculator again in the future, you don't need to reinstall anything. Just open your terminal in the project folder , activate your Virtual Environment and run:
1. **Windows:** `venv\Scripts\activate` (ComandPrompt) or `.\venv\Scripts\Activate.ps1` (PowerShell)  *(Mac: `source venv/bin/activate`)* ( To Activate Existing Environment )
2. `python main.py` (To run the Calculator)
## Quick Troubleshooting
* **`'python' is not recognized as an internal or external command`:**
  You likely missed checking **"Add python.exe to PATH"** during Step 1. Re-run the Python installer, click **Modify**, and make sure the PATH option is checked.
* **`python` doesn't work on Mac/Linux:**
  Try replacing `python` with `python3` in all commands above (e.g., `python3 -m pip install -r requirements.txt` and `python3 main.py`).
