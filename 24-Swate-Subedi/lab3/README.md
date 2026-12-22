# LAB 3: Bresenham’s Line Algorithm

## Objectives

1. To understand the Bresenham’s line drawing algorithm, which uses integer arithmetic for efficient rasterization of lines.
2. To implement the algorithm in a program with graphical output.

## Theory

### Bresenham’s Line Algorithm

In computer graphics, a line is drawn by turning on individual pixels on the screen to approximate a straight line between two points. Since digital displays use a grid of pixels, drawing a perfect line requires selecting the most appropriate pixels to closely represent the desired geometric line.

Bresenham’s Line Drawing Algorithm is an efficient method for drawing straight lines on a raster display using only integer calculations. It was developed by Jack E. Bresenham in 1962 for use in plotters but is widely used in computer graphics today. A great advantage of this algorithm is that it can be adapted to display circles and other curves.

The key idea is to determine which pixel is the best choice at each step to approximate the true line. For a line with a slope between 0 and 1, the algorithm starts from one endpoint and moves horizontally one pixel at a time, choosing between two possible vertical pixel positions based on a decision parameter. This parameter is updated incrementally, making the algorithm very efficient. It selects the pixels that minimize the distance to the true line.

### Derivation (positive slope, |m| < 1)

Pixel positions are determined by sampling at unit x intervals. Starting from the left end position (x₀, y₀) of a given line, we step to each successive column and plot the pixel whose scan line y value is closest to the line path.

Assuming the pixel at (xₖ, yₖ) has been determined, we next decide which pixel to plot in column xₖ₊₁. Our choices are (xₖ + 1, yₖ) and (xₖ + 1, yₖ + 1).

At sampling position xₖ + 1, we label the vertical pixel separations from the mathematical line path d₁ and d₂.

```
 yₖ+1  ●  ← upper pixel
       |  d₂
 y     ×  ← true line
       |  d₁
 yₖ    ●  ← lower pixel
     xₖ+1
```

The y-coordinate on the line at column xₖ + 1 is:

```
y = m(xₖ + 1) + b                                  ...(1)
```

Then,

```
d₁ = y − yₖ
   = m(xₖ + 1) + b − yₖ                            ...(2)

d₂ = (yₖ + 1) − y
   = yₖ + 1 − m(xₖ + 1) − b                        ...(3)

d₁ − d₂ = 2m(xₖ + 1) − 2yₖ + 2b − 1
        = 2(Δy/Δx)(xₖ + 1) − 2yₖ + 2b − 1
```

Defining the decision parameter pₖ = Δx(d₁ − d₂):

```
pₖ = 2Δy(xₖ + 1) − 2Δx·yₖ + 2Δx·b − Δx
   = 2Δy·xₖ − 2Δx·yₖ + 2Δy + Δx(2b − 1)
   = 2Δy·xₖ − 2Δx·yₖ + c                           ...(4)

where c = 2Δy + Δx(2b − 1)
```

The sign of pₖ is the same as the sign of d₁ − d₂, since Δx > 0.

**Case I:** If pₖ ≥ 0, then d₂ ≤ d₁, so the pixel at yₖ + 1 is at least as close to the line. The next pixel is (xₖ + 1, yₖ + 1).

**Case II:** If pₖ < 0, then d₁ < d₂, so the pixel at yₖ is closer to the line. The next pixel is (xₖ + 1, yₖ).

### Recurrence Relation

```
pₖ₊₁ = 2Δy·xₖ₊₁ − 2Δx·yₖ₊₁ + c

pₖ₊₁ − pₖ = 2Δy(xₖ₊₁ − xₖ) − 2Δx(yₖ₊₁ − yₖ)
          = 2Δy − 2Δx(yₖ₊₁ − yₖ)        (since xₖ₊₁ = xₖ + 1)
```

So the decision parameter for the current column can be found from the previous one. Here (yₖ₊₁ − yₖ) is either 0 or 1, depending on the sign of pₖ:

| Condition | Next pixel | Next decision parameter |
|-----------|------------|-------------------------|
| pₖ ≥ 0 | (xₖ + 1, yₖ + 1) | pₖ₊₁ = pₖ + 2Δy − 2Δx |
| pₖ < 0 | (xₖ + 1, yₖ) | pₖ₊₁ = pₖ + 2Δy |

### Initial Decision Parameter (p₀)

```
p₀ = 2Δy·x₀ − 2Δx·y₀ + 2Δy + Δx(2b − 1)

Since b = y₀ − mx₀ = y₀ − (Δy/Δx)x₀,

p₀ = 2Δy − Δx
```

## Algorithm

```
1) Start
2) Declare variables x1, y1, x2, y2, x, y, lx, ly, Δx, Δy, p
3) Read values of x1, y1, x2, y2
4) Calculate:
       Δx = abs(x2 − x1)
       Δy = abs(y2 − y1)
5) If x2 > x1, lx = 1; else lx = −1
6) If y2 > y1, ly = 1; else ly = −1
7) Set x = x1, y = y1 and plot (x, y)
8) If Δx > Δy (i.e. |m| < 1):
       p = 2Δy − Δx
       Repeat Δx times:
           x = x + lx
           If p < 0:
               p = p + 2Δy
           Else:
               y = y + ly
               p = p + 2Δy − 2Δx
           Plot (x, y)
   Else:
       p = 2Δx − Δy
       Repeat Δy times:
           y = y + ly
           If p < 0:
               p = p + 2Δx
           Else:
               x = x + lx
               p = p + 2Δx − 2Δy
           Plot (x, y)
9) Stop
```

## Advantages over DDA

1. Uses only integer arithmetic, eliminating rounding errors.
2. More efficient computation (no division or floating-point multiplication).
3. Generally produces better-quality lines with more consistent brightness.
4. Easily adaptable for drawing other primitives like circles and ellipses.

## Applications

1. Raster graphics rendering
2. Plotters and printers
3. 2D game development
4. Computer-aided design (CAD) software

## Software Required

C Compiler (e.g., Turbo C++ / Code::Blocks with `graphics.h` library)

## Lab Tasks

1. Write a C program to draw a line between two user-input points using Bresenham’s Line Drawing algorithm, and display each plotted point (x, y) in a table format.

## Discussion

In this lab, we implemented Bresenham’s line drawing algorithm in Python to plot straight lines and create an 8 × 8 chessboard. Unlike the DDA algorithm, which uses decimal numbers and rounding, Bresenham’s algorithm relies only on whole-number addition and subtraction. It uses a simple decision parameter to track the error between the actual line and the pixel grid, picking the closest pixel at each step. Building the chessboard tested the code on horizontal and vertical lines. The plotted pixel coordinates matched manual calculations, with only slight jagged edges appearing on diagonal lines due to the square pixel grid.

## Conclusion

Bresenham’s algorithm was successfully implemented in Python to draw both single lines and a complete chessboard grid. The experiment showed that whole-number math makes the algorithm faster than floating-point methods like DDA and avoids rounding errors, and that basic line-drawing code can be combined to build structured 2D graphics.
