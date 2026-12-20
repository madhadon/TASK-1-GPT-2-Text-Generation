### Step 6: Install Accelerate

Accelerate is a Hugging Face library required by the Transformers Trainer API to manage model training on CPU or GPU.

Install Accelerate inside the activated virtual environment:

```powershell
python -m pip install --upgrade "accelerate>=1.1.0"
```

Verify the installation:

```powershell
python -c "import accelerate; print(accelerate.__version__)"
```

**Expected Result:** The installed Accelerate version should be 1.1.0 or higher.

### Step 7: Install Remaining Dependencies

Install the required Hugging Face libraries:

```powershell
python -m pip install transformers datasets
```

Alternatively, install all project dependencies:

```powershell
python -m pip install -r requirements.txt
```

**Important:**
- Activate the virtual environment before installing packages.
- PyTorch and Accelerate must be installed in the same virtual environment.
- Accelerate version 1.1.0 or higher is required by the training configuration used in this project.
- If the Trainer reports a missing Accelerate dependency, upgrade it using the command above.
