# LAB 2: DDA Line Graphing

## Objectives

1. To understand the basic concept of line drawing in computer graphics.
2. To study the Digital Differential Analyzer (DDA) line drawing algorithm.
3. To learn how to calculate the intermediate points between two given endpoints of a line.
4. To implement the DDA algorithm and display a straight line on the screen.
5. To understand the role of incremental values and rounding in raster graphics.

## Theory

Computer graphics is the field of computing that deals with creating, storing and displaying pictures and graphical objects using a computer. A line is one of the basic graphical elements used to form shapes, diagrams, charts and other images. In a raster display, a line is represented by a collection of pixels arranged so that they appear as a straight line.

A line can be defined by two endpoints, (x1, y1) and (x2, y2). However, these coordinates may not be enough to determine all the pixels required to display the line. A line drawing algorithm calculates suitable intermediate pixel positions so that the displayed line looks continuous and follows the required direction.

The Digital Differential Analyzer (DDA) is a simple incremental scan-conversion algorithm used to draw a straight line between two endpoints. It calculates the difference between the x-coordinates and y-coordinates, determines the number of steps, and then increments the coordinates gradually. The calculated floating-point coordinates are rounded to the nearest integer pixel positions.

### 1. DDA Line Drawing Algorithm

The DDA algorithm divides a line into a number of small steps. The number of steps is selected according to the larger absolute difference between the x-coordinates and y-coordinates. This ensures that the coordinate with the greater change advances by one unit in each step, while the other coordinate advances by a fractional amount when necessary.

For endpoints (x1, y1) and (x2, y2):

```
dx = x2 - x1
dy = y2 - y1
steps = max(|dx|, |dy|)
Xinc = dx / steps
Yinc = dy / steps
```

Starting from the first endpoint, the algorithm repeatedly adds `Xinc` to x and `Yinc` to y. At every step, the values are rounded to the nearest integer and the corresponding pixel is plotted. This continues until the final endpoint is reached.

### 2. Steps of the DDA Algorithm

1. Read the starting point (x1, y1) and ending point (x2, y2).
2. Calculate dx = x2 - x1 and dy = y2 - y1.
3. Find the number of steps using the maximum of |dx| and |dy|.
4. Calculate the x and y increments by dividing dx and dy by the number of steps.
5. Start from (x1, y1), plot the rounded pixel coordinate, and update x and y using the increments.
6. Repeat until all steps have been completed and the line reaches its endpoint.

### 3. Example of DDA Line Graphing

Consider a line from (2, 3) to (10, 7).

```
dx = 10 - 2 = 8
dy = 7 - 3 = 4
steps = max(|8|, |4|) = 8
Xinc = 8 / 8 = 1
Yinc = 4 / 8 = 0.5
```

Therefore, x increases by 1 and y increases by 0.5 at each step. The calculated coordinates are rounded to obtain the pixel positions.

**Table 1: Calculation of pixel positions using DDA**

| Step | x | y | Plotted pixel (rounded) |
|------|------|-----|---------|
| 0 | 2.0 | 3.0 | (2, 3) |
| 1 | 3.0 | 3.5 | (3, 4) |
| 2 | 4.0 | 4.0 | (4, 4) |
| 3 | 5.0 | 4.5 | (5, 5) |
| 4 | 6.0 | 5.0 | (6, 5) |
| 5 | 7.0 | 5.5 | (7, 6) |
| 6 | 8.0 | 6.0 | (8, 6) |
| 7 | 9.0 | 6.5 | (9, 7) |
| 8 | 10.0 | 7.0 | (10, 7) |

The algorithm begins at the first endpoint and calculates each next position by adding the fixed increments. The rounded coordinates are the pixels selected for displaying the line. The final plotted pixel is the ending point (10, 7).

## Discussion

In this lab, the DDA algorithm was studied and used to understand how a straight line is generated on a raster screen. The intermediate pixel positions between two endpoints were calculated using the differences in the x- and y-coordinates. This helped demonstrate how a mathematical line is converted into a set of screen pixels.

1. **Calculation of differences:** dx and dy represent the horizontal and vertical changes between the two endpoints. They determine the direction and slope of the line, and are used in all further steps.
2. **Number of steps:** The larger absolute difference between dx and dy is selected. This makes sure that the line advances smoothly along its major direction and that the required intermediate points are generated.
3. **Increment values:** The x and y increments are obtained by dividing dx and dy by the number of steps. These may be whole or fractional values, and a fixed increment is added at every iteration.
4. **Rounding of coordinates:** DDA may produce decimal values, but a raster display uses integer pixel positions, so each coordinate is rounded to the nearest integer before plotting.
5. **Plotting the line:** The algorithm plots each calculated pixel from the first endpoint to the second, forming an approximate straight line. The example confirms that the method works for a line with both horizontal and vertical changes.

The DDA algorithm is easy to understand and implement because it uses simple addition and division. It can draw lines with positive or negative slopes, in different directions, by using the signed values of dx and dy. However, it uses floating-point calculations and rounding, which may introduce small errors during repeated calculations.

The number of steps depends on the larger coordinate difference, not on the distance between the endpoints. This provides enough intermediate positions to create a connected-looking line. The accuracy and appearance of the line depend on the selected pixel positions and the display resolution.

Through this experiment, the relationship between coordinate geometry and raster graphics became clearer. DDA demonstrates how a continuous mathematical line can be approximated by discrete pixels, a basic process in computer graphics.

## Conclusion

In this lab, the DDA line drawing algorithm was studied and implemented. The values of dx, dy, number of steps and coordinate increments were calculated to generate intermediate points between two endpoints, and the coordinates were rounded to obtain the pixel positions.

The experiment helped develop an understanding of how a straight line is drawn on a raster display using incremental calculations. It also showed the importance of rounding and selecting the correct number of steps. Therefore, the objectives of the lab were fulfilled.

Overall, this lab provided practical knowledge of line generation and the conversion of mathematical coordinates into screen pixels. These concepts can be used as a foundation for studying other computer graphics algorithms and operations.
