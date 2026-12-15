# Optional Setup Instructions


This document lists different approaches for setting up your machine and using the code in this repository. I recommend browsing through the different sections from top to bottom and then deciding which approach best suits your needs.

&nbsp;

## Quickstart

If you already have a Python installation on your machine, the quickest way to get started is to install the package requirements from the [../requirements.txt](../requirements.txt) file by executing the following pip installation command from the root directory of this code repository:

```bash
pip install -r requirements.txt
```

<br>

> **Note:** If you are running any of the notebooks on Google Colab and want to install the dependencies, upload `requirements.txt` from the repository root and run the following code in a new cell at the top of the notebook:
> `pip install uv && uv pip install --system -r requirements.txt`
> Optionally, after cloning the repository, you can install the dependencies for all bonus materials with `uv pip install --group bonus` from the project root. This is useful if you don't want to install them separately as you check out the optional bonus materials later on.


&nbsp;
# Local Setup

This section provides recommendations for running the ForgeLLM code locally. Note that the code in the main chapters of ForgeLLM is designed to run on conventional laptops within a reasonable timeframe and does not require specialized hardware. All main chapters were tested on an M3 MacBook Air laptop. Additionally, if your laptop or desktop computer has an NVIDIA GPU, the code will automatically take advantage of it.

&nbsp;
## Setting up Python

If you don't have Python set up on your machine yet, I have written about my personal Python setup preferences in the following directories:

- [01_optional-python-setup-preferences](./01_optional-python-setup-preferences)
- [02_installing-python-libraries](./02_installing-python-libraries)

The *Using DevContainers* section below outlines an alternative approach for installing project dependencies on your machine.

&nbsp;

## Using Docker DevContainers

As an alternative to the *Setting up Python* section above, if you prefer a development setup that isolates a project's dependencies and configurations, using Docker is a highly effective solution. This approach eliminates the need to manually install software packages and libraries and ensures a consistent development environment. You can find more instructions for setting up Docker and using a DevContainer:

- [03_optional-docker-environment](03_optional-docker-environment)

&nbsp;

## Visual Studio Code Editor

There are many good options for code editors. A recommended choice is the popular open-source Visual Studio Code (VSCode) editor, which can be easily enhanced with many useful plugins and extensions (see the *VSCode Extensions* section below for more information). Download installers for macOS, Linux, and Windows from the official VSCode website.

&nbsp;

## VSCode Extensions

If you are using Visual Studio Code (VSCode) as your primary code editor, you can find recommended extensions in the `.vscode` subfolder. These extensions provide enhanced functionality and tools helpful for this repository.

To install these, open this "setup" folder in VSCode (File -> Open Folder...) and then click the "Install" button in the pop-up menu on the lower right.

Alternatively, you can move the `.vscode` extension folder into the root directory of the ForgeLLM repository:

```bash
mv setup/.vscode ./
```

Then, VSCode automatically checks if the recommended extensions are already installed on your system every time you open the `ForgeLLM` main folder.

&nbsp;

# Cloud Resources

This section describes cloud alternatives for running the ForgeLLM code.

While the code can run on conventional laptops and desktop computers without a dedicated GPU, cloud platforms with NVIDIA GPUs can substantially improve the runtime of the code, especially in chapters 5 to 7.

&nbsp;

## Using Lightning Studio

For a smooth development experience in the cloud, you can use the Lightning AI Studio platform, which allows users to set up a persistent environment and use both VSCode and Jupyter Lab on cloud CPUs and GPUs.

Once you start a new Studio, you can open the terminal, navigate to your cloned ForgeLLM repository, and install the dependencies:

```bash
cd ForgeLLM
pip install -r requirements.txt
```

(In contrast to Google Colab, these only need to be executed once since the Lightning AI Studio environments are persistent, even if you switch between CPU and GPU machines.)

Then, navigate to the Python script or Jupyter Notebook you want to run. Optionally, you can also easily connect a GPU to accelerate the code's runtime, for example, when you are pretraining ForgeLM in chapter 5 or finetuning it in chapters 6 and 7.

&nbsp;

## Using Google Colab

To use a Google Colab environment in the cloud, open Google Colab and load the respective chapter notebook by dragging the notebook into the *Upload* field.

Also make sure you upload the relevant files (dataset files and .py files the notebook is importing from) to the Colab environment as well.

You can optionally run the code on a GPU by changing the *Runtime* type in Colab.


&nbsp;

# Questions?

If you have any questions, please reach out through the ForgeLLM project discussions.
