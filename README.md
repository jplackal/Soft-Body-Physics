Soft-Body-Physics

GitHub: [https://github.com/jplackal/Soft-Body-Physics]

Play the game: [https://jplackal.itch.io/soft-body-physics]

HOW IT WORKS

Basically how this system works is each point is a class with its velocity, position and other statistics.

1. Points

Each point has these properties:

- coordinates
- colors
- friction
- elasticity
- mass
- rotation

Then a calculate function calculates the points simple physics such as how it moves around and how it bounces.

First it applies friction, then moves the point using its velocity. Then if its outside the bounds, using elasticity it bounces accordingly. Gravity is also applied to the point.

2. Springs

The next layer of classes is the spring.

The heart of this simulation is the spring. This is what lets points interact and what overall creates the simple soft body physics.

For a spring it has these parameters and variables:

1. start

This is the starting point object where the line connects to.

2. end

This is the end point object.

3. strength

Changing this parameter can cause lots of dangerous changes. With too much power the points its connected to glitch out and everything gets destroyed.

The best settings are around 0.05 to 0.3. Anything higher can cause the spring to glitch everything out and mess stuff up.

4. dampening

Using this the spring absorbs some energy and effectively dampens its movement.

Also keeping this low usually helps, around 0.02 - 0.05. If its higher than that it gets worse, especially when having a high strength level.

5. target length

This is the length the spring wants to achieve. If the current distance between the 2 points is less than this then the spring will cause the 2 points to repel.

If the distance is greater than the target length then the spring pulls the points together.

6. target angle

I mainly implemented this to stop collapsing from happening but it really didn't do much.

Collapsing happens when you apply too much force to a point in a shape. This force causes it to invert or lock in some other position, causing whole sections of the shape to fold in on itself and "collapse".

7. rotational stiffness

This works with the target angle and helps state how powerful the rotation of the point should be.

3. Shapes

The third level of classes are shapes.

These are the objects you see on screen such as a rectangle.

Each shape has its own set of corresponding points and springs which lets it move around.

It also has a set of outer points and outer lines. These are the points and lines that are on the outside of the polygon.

This way when sensing collision between the points and lines of another polygon, its not necessary to calculate every single polygon's points compared to every other polygon's points. This helps with lag and also lets the simulation run faster.

Shapes initialize in 3 different ways.

1. Polygon / ball shape

The first way is to have an n-sided polygon where every point is connected to every other point.

This allows for a ball shaped form to appear. Although when you add too many points the line count increases exponentially and also creates lag.

From the highish strength for the springs it glitches out and bugs around the screen, so the limit for that form is usually around 10. But it can also vary when you change the strength for the springs.

2. Rectangle / grid shape

The second way a shape can initialize is through the rectangle form.

This is the way I recommend as the shapes produced become a lot more jelly like and have better collision physics.

Also at the end of the creation of points it iterates through adding lines so that each point is connected to its nearby neighbors.

3. Custom polygons

You can also create custom polygons by initializing a shape with a list of points.

Shapes also have their own draw function.

In this draw function they first draw all the springs in the background, then they draw all of the points on top so it all looks more seamless.

They also have their own calculate function which calculates all the springs and points belonging to that shape.

4. Collision

Collision is handled by checking the outer points of one shape against the outer lines of another shape.

First it finds the closest position on a line to a point. Then it calculates the distance between them.

If the distance is less than the collision distance, the point gets pushed away from the line.

It also checks the velocity of the point so it doesn't keep moving into the line.

This allows shapes to collide with each other without having to check every point against every other point.

5. Physics calculations

The simulation uses multiple substeps and collision passes.

Substeps divide each frame into smaller physics updates. This helps make the simulation more stable because the springs and collisions get calculated more frequently.

Collision passes repeat the collision calculations multiple times during each substep. This helps prevent points from passing through other shapes.

6. Functions

Most functions in this project that apply to all polygons use this format:

for i in shapes:
    i.(method_here)()

This was to make it simple to implement global things like drawing every polygon and also calculating forces from the springs.

For example, the calc_all() function iterates through every shape and calls its calculate function.

This makes it much easier to add new shapes without having to individually calculate every single one.

CONTROLS

- Arrow keys: Move the camera
- Mouse: Select and drag points
- C: Change the selected shape's color
- A: Add a rectangular grid at the mouse position
- L: Lock / unlock a point
- BACKSPACE: Delete a point

NOTES

This is still a work in progress and some of the physics aren't perfect.

One of the biggest problems is that with too much spring strength or too much force applied to a shape, it can start glitching or collapsing.

There is still a lot that could be improved with the collision system and rotational physics.