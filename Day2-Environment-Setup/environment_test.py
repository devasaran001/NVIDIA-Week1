import sys
import platform



print("=" * 40)
print("NVIDIA AI PROGRAM")
print("ENVIRONMENT VERIFICATION")
print("=" * 40)

print("Python Version:", sys.version)
print("Operating System:", platform.system())
print("Architecture:", platform.architecture()[0])

print()
print("Testing Python Operations:")
a, b = 20, 10
print("Addition:", a + b)
print("Multiplication:", a * b)

print()
if a + b == 30 and a * b == 200:
    print("Environment Setup Successful!")
else:
    print("Arithmetic check failed")
