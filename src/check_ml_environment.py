
import sys
import importlib

print("=" * 65)
print("MACHINE LEARNING ENVIRONMENT CHECK")
print("=" * 65)

print("\nPYTHON INFORMATION")
print("-" * 50)
print("Python version:", sys.version)
print("Python executable:", sys.executable)

# Required libraries
libraries = [
    "numpy",
    "pandas",
    "scipy",
    "sklearn",
    "matplotlib",
    "seaborn",
    "shap",
    "xgboost"
]

print("\nLIBRARY AVAILABILITY")
print("-" * 50)

available = []
unavailable = []

for library in libraries:

    try:
        module = importlib.import_module(library)
        version = getattr(module, "__version__", "Version unavailable")

        print(f"{library}: AVAILABLE ({version})")
        available.append(library)

    except Exception as error:

        print(f"{library}: NOT AVAILABLE")
        print("Reason:", str(error).splitlines()[0])
        unavailable.append(library)

# Final summary
print("\n" + "=" * 65)
print("ENVIRONMENT SUMMARY")
print("=" * 65)

print("Available libraries:", len(available))
print("Unavailable libraries:", len(unavailable))

print("\nAvailable:")
print(available)

print("\nUnavailable:")
print(unavailable)

print("\n" + "=" * 65)
print("ENVIRONMENT CHECK COMPLETED")
print("=" * 65)
