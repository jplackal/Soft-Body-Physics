# Soft-Body-Physics
HOW IT WORKS


basicly how this system works is each point is a class with its velocity position and other statistics

1. coordinates

2. colors

3. friction

4. elasticity

5. rotation

then a calculate function calculates the points simple physics such as how it moves around and how it bounces
first it adds friction then moves then point using its velocity and rotational velocity
then if its outside bounds then using elasticity it bounces accordingly
the next layer of classes is the spring
the heart of this simulation is the spring this is what lets points interact and more and what overall creates the simple softbody physics.

for a spring it has these paremeters and variables

1. start

this is the starting point object where the line connects too

2. end

this is the end point object

3. strenght

changing this parameter an cause lots of dangerous changes with too much power the points its connected too glitch out and every gets destroyed the best settings are around 0.05 too 0.3 anything higher cuases the spring to glitch 
everything out and mess stuff up.

4. dampening 

using this the spring absorbs some energy and effectivly dampenens its movement
also keeping this low helps useually around 0.02 - 0.05 if its higher than that it gets worse then having a high strenght level

5. target lenght

this is the length the spring wants to achieve if the current distance between the 2 points is less than this than the spring will cause the 2 points to repel

6. target angle

i mainly implimented this to stop collapsing from happenening but it really didnt do anything
collapsing happens when you apply to much force to a point in a shape then this force causes it to invert or lock in some other position causing whole sections of the shape to fold in on itself and "collapse"

7. rotational stiffness 

this works with the target angle and helps state how powerful the rotation of the point should be 

the third level of classes are shapes

these are the objects you see on screen such as a rectangle
each shapes has its own set of corresponding points and springs which lets it move around also it has a set of outer points and outer lines these are the points and lines that are on the outside of the polygon, this way when sensing collision between the point and the lines of another polygon its not necessary to calculate every single polygons points compared to every other this helps lag and also lets the simulation run faster

shapes initialize in 2 different ways

the first way is to have an n sided polygon where every point is connected to every other point
this allow for a ball shaped form to appear although when you add too many points the line count increases exponentially and also creates lag and from the highish strenght for the springs it glitches out and bugs around the screen so the limit for that form is usually around 10 but it can also vary when you change the strenght for the springs

the second way a spring can initialize is through the rectangle form 
this is the way i recommend as the shapes produced become a lot more jelly like and have better colision physics
also at the end of the creation of points it iterates through adding lines so that each line is connected to each of its 9 neighbors that surround it 

shapes also have there own draw function
in this draw function they first draw all the springs in the backround then they draw all of the points on top so it all looks more seamless
then they also

functions

most functions in this project that apply to all polygons use this format
for i in shapes:
    i.(method here)()
this was to make it simple to implements global things like drawing every polygon and also calculating forces from the spring

2^n

1 + 1 = 1 * 2 = 2 = 2^1
2 + 2 = 2 * 2 = 4 = 2^2
4 + 4 = 4 * 2 = 8 = 2^3
8 + 8 = 8 * 2 = 16 = 2^4
16 + 16 = 16 * 2 = 32 = 2^5
32 + 32 = 32 * 2 = 64 = 2^6
64 + 64 = 64 * 2 = 128 = 2^7
128 + 128 = 128 * 2 = 256 = 2^8
256 + 256 = 256 * 2 =  512 = 2^9
512 + 512 = 512 * 2 = 1024 = 2^10
1024 + 1024 = 1024 * 2 = 2048 = 2^11
2048 + 2048 = 2048 * 2 = 4096 = 2^12
4096 + 4096 = 4096 * 2 = 8192 = 2^13
8192 + 8192 = 8192 * 2 = 16384 = 2^14
16384 + 16384 = 16384 * 2 = 32768 = 2^15

3^n

1 + 1 + 1 = 1 * 3 = 3 = 3^1
3 + 3 + 3 = 3 * 3 = 9 = 3^2
9 + 9 + 9 = 9 * 3 = 27 = 3^3
27 + 27 + 27 = 27 * 3 = 81 = 3^4
81 + 81 + 81 = 81 * 3 = 243 = 3^5

4^n

1 + 1 + 1 + 1 = 1 * 4 = 4 = 4^1
4 + 4 + 4 + 4 = 4 * 4 = 16 = 4^2
16 + 16 + 16 + 16 = 16 * 4 = 64 = 4^3
64 + 64 + 64 + 64 = 64 * 4 = 256 = 4^4
256 + 256 + 256 + 256 = 256 * 4 = 1024 = 4^5
1024 + 1024 + 1024 + 1024 = 1024 * 4 = 4096 = 4^6
4096 + 4096 + 4096 + 4096 = 4096 * 4 = 16384 = 4^7

5^n

1 + 1 + 1 + 1 + 1 = 1 * 5 = 5 = 5^1
5 + 5 + 5 + 5 + 5 = 5 * 5 = 25 = 5^2
25 + 25 + 25 + 25 + 25 = 25 *5 = 125 = 5^3

6^n

7^n

8^n

9^n

10^n

1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 = 1 * 10 = 10 = 10^1





































wddwhgehfkhaefhhjsejghjvgafsegvjhefsvgjhsavgjevgjhefvjgh wughwllo so seriuoiulsy i men ai fin for eiral erjc doaue ksj owje fhf d skfjd it ajs dkjf ejejek ksjdijd kjn 