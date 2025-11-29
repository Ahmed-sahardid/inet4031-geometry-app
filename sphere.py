import math

def sphereVolume(radius):
    return (4/3) * math.pi * (radius ** 3)

def surfaceArea(radius):
    return 4 * math.pi * (radius ** 2)

def prompt():
    print()
    print("----------------------------------------------------")
    print("PYTHON PROGRAM TO FIND THE VOLUME OF A SPHERE")
    print("----------------------------------------------------")

    radius = float(input("Please Enter the radius: "))

    volume = sphereVolume(radius)
    print(f"Volume of sphere: {volume}")

if __name__ == '__main__':
    prompt()
