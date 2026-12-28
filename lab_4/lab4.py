
import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    while True:
        points.append((x1, y1))

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy

    return points

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

points = bresenham(x1, y1, x2, y2)

print("\nPlotted Points:")
print("----------------")
print("  X\t  Y")
print("----------------")

for x, y in points:
    print(f"  {x}\t  {y}")

x_values = [p[0] for p in points]
y_values = [p[1] for p in points]

plt.plot(x_values, y_values, 'ro-', label="Bresenham Line")
plt.title("Bresenham's Line Drawing Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.legend()
plt.axis("equal")
plt.show()
