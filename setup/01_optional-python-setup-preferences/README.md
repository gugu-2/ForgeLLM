# Python Setup Tips



There are several ways to install Python and set up your computing environment. Here, I share my personal preferences.

<br>

> **Note:**
> If you are running any of the notebooks on Google Colab and want to install the dependencies, upload `requirements.txt` from the repository root and run the following code in a new cell at the top of the notebook and skip the rest of this tutorial:
> `pip install uv && uv pip install --system -r requirements.txt`

The remaining sections below describe how you can manage your Python environment and packages on your local machine.

Long-time users of Conda and pip may find that the `uv` package provides a faster and more efficient way to install packages and resolve dependencies.

I recommend starting with *Option 1: Using uv* as it is the more modern approach in 2025. If you encounter problems with *Option 1*, consider *Option 2: Using Conda*.

In this tutorial, I am using a computer running macOS, but this workflow is similar for Linux machines and may work for other operating systems as well.


&nbsp;
# Option 1: Using uv

This section guides you through the Python setup and package installation procedure using `uv` via its `uv pip` interface. The `uv pip` interface may feel more familiar to most Python users who have used pip before than the native `uv` commands.

&nbsp;
> **Note:**
> There are alternative ways to install Python and use `uv`. For example, you can install Python directly via `uv` and use `uv add` instead of `uv pip install` for even faster package management.
>
> If you are a macOS or Linux user and prefer the native `uv` commands, refer to the [./native-uv.md tutorial](./native-uv.md) and the official `uv` documentation.
>
> The `uv add` syntax also applies to Windows users. However, I found that some dependencies in the `pyproject.toml` cause problems on Windows. So, for Windows users, I recommend `pixi` instead, which has a similar `pixi add` workflow like `uv add`. For more information, see the [./native-pixi.md tutorial](./native-pixi.md).
>
> While `uv add` and `pixi add` offer additional speed advantages, I think that `uv pip` is slightly more user-friendly, making it a good starting point for beginners. However, if you're new to Python package management, the native `uv` interface is also a great opportunity to learn it from the start. It's also how I use `uv` now, but I realize the barrier to entry is a bit higher if you are coming from `pip` and `conda`.




&nbsp;
## 1. Install Python (if not installed)

If you haven't manually installed Python on your system before, I highly recommend doing so. This helps prevent potential conflicts with your operating system's built-in Python installation, which could lead to issues.

However, even if you have installed Python on your system before, check if you have a modern version of Python installed (I recommend 3.10 or newer) by executing the following code in the terminal:

```bash
python --version
```
If it returns 3.10 or newer, no further action is required.

&nbsp;
> **Note:**
> If `python --version` indicates that no Python version is installed, you may also want to check `python3 --version` since your system might be configured to use the `python3` command instead.

&nbsp;
> **Note:**
> I recommend installing a Python version that is at least 2 versions older than the most recent release to ensure PyTorch compatibility. For example, if the most recent version is Python 3.13, I recommend installing version 3.10 or 3.11.

Otherwise, if Python is not installed or is an older version, you can install it for your operating system as described below.

<br>

**Linux (Ubuntu/Debian)**

```bash
sudo apt update
sudo apt install python3.10 python3.10-venv python3.10-dev
```

<br>

**macOS**

If you use Homebrew, install Python with:

```bash
brew install python@3.10
```

Alternatively, download and run the installer from the official Python website.

<br>

**Windows**

Download and run the installer from the official Python website.


&nbsp;

## 2. Create a virtual environment

I highly recommend installing Python packages in a separate virtual environment to avoid modifying system-wide packages that your OS may depend on. To create a virtual environment in the current folder, follow the three steps below.

<br>

**1. Install uv**

```bash
pip install uv
```

<br>

**2. Create the virtual environment**

```bash
uv venv --python=python3.10
```

<br>

**3. Activate the virtual environment**

```bash
source .venv/bin/activate
```

&nbsp;
> **Note:**
> If you are using Windows, you may have to replace the command above by `source .venv/Scripts/activate` or `.venv/Scripts/activate`.



Note that you need to activate the virtual environment each time you start a new terminal session. For example, if you restart your terminal or computer and want to continue working on the project the next day, simply run `source .venv/bin/activate` in the project folder to reactivate your virtual environment.

Optionally, you can deactivate the environment by executing the command `deactivate`.

&nbsp;
## 3. Install packages

After activating your virtual environment, you can install Python packages using `uv`. For example:

```bash
uv pip install packaging
```

To install all required packages from a `requirements.txt` file (such as the one located at the top level of the ForgeLLM repository) run the following command, assuming the file is in the same directory as your terminal session:

```bash
uv pip install -r requirements.txt
```

&nbsp;

> **Note:**
> If you have problems with the command above due to certain dependencies (for example, if you are using Windows), you can always fall back to using regular pip:
> `pip install -r requirements.txt`

&nbsp;

> **Optional dependencies for bonus materials:**
> To include the optional dependencies used throughout the bonus materials, install the `bonus` dependency group from the project root:
>  `uv pip install --group bonus`
> This is useful if you don't want to install them separately as you check out the optional bonus materials later on.

<br>

**Finalizing the setup**

That’s it! Your environment should now be ready for running the code in the repository.

Optionally, you can run an environment check by executing the `python_environment_check.py` script in this repository:

```bash
python setup/02_installing-python-libraries/python_environment_check.py
```

If you encounter any issues with specific packages, try reinstalling them using:

```bash
uv pip install packagename
```

(Here, `packagename` is a placeholder name that needs to be replaced with the package name you are having problems with.)

If problems persist, consider reaching out through the ForgeLLM project discussions or working through the *Option 2: Using Conda* section below.

<br>

**Start working with the code**

Once everything is set up, you can start working with the code files. For instance, launch JupyterLab by running:

```bash
jupyter lab
```

&nbsp;
> **Note:**
> If you encounter problems with the jupyter lab command, you can also start it using the full path inside your virtual environment. For example, use `.venv/bin/jupyter lab` on Linux/macOS or `.venv\Scripts\jupyter-lab` on Windows.

&nbsp;
<br>
<br>
&nbsp;

# Option 2: Using Conda



This section guides you through the Python setup and package installation procedure using `conda` via miniforge.

In this tutorial, I am using a computer running macOS, but this workflow is similar for Linux machines and may work for other operating systems as well.


&nbsp;
## 1. Download and install Miniforge

Download miniforge from the official conda-forge miniforge release page.

Depending on your operating system, this should download either an `.sh` (macOS, Linux) or `.exe` file (Windows).

For the `.sh` file, open your command line terminal and execute the following command

```bash
sh ~/Desktop/Miniforge3-MacOSX-arm64.sh
```

where `Desktop/` is the folder where the Miniforge installer was downloaded to. On your computer, you may have to replace it with `Downloads/`.

Next, step through the download instructions, confirming with "Enter".


&nbsp;
## 2. Create a new virtual environment

After the installation was successfully completed, I recommend creating a new virtual environment called `LLMs`, which you can do by executing

```bash
conda create -n LLMs python=3.10
```

> Many scientific computing libraries do not immediately support the newest version of Python. Therefore, when installing PyTorch, it's advisable to use a version of Python that is one or two releases older. For instance, if the latest version of Python is 3.13, using Python 3.10 or 3.11 is recommended.

Next, activate your new virtual environment (you have to do it every time you open a new terminal window or tab):

```bash
conda activate LLMs
```


&nbsp;
## Optional: styling your terminal

If you want to style your terminal similar to mine so that you can see which virtual environment is active, check out the Oh My Zsh project.

&nbsp;
## 3. Install new Python libraries



To install new Python libraries, you can now use the `conda` package installer. For example, you can install JupyterLab and watermark as follows:

```bash
conda install jupyterlab watermark
```

You can also still use `pip` to install libraries. By default, `pip` should be linked to your new `LLMs` conda environment.

&nbsp;
## 4. Install PyTorch

PyTorch can be installed just like any other Python library or package using pip. For example:

```bash
pip install torch
```

However, since PyTorch is a comprehensive library featuring CPU- and GPU-compatible codes, the installation may require additional settings and explanation (see the *A.1.3 Installing PyTorch* section in ForgeLLM for more information).

It's also highly recommended to consult the installation guide menu on the official PyTorch website.

&nbsp;
## 5. Installing Python packages and libraries used in ForgeLLM

Please refer to the [Installing Python packages and libraries used in ForgeLLM](../02_installing-python-libraries/README.md) document for instructions on how to install the required libraries.

<br>

---




Any questions? Please feel free to reach out through the ForgeLLM project discussions.
