Hi and welcome to Stroke-it, a Houdini tool for creating realistic oil and acrylic brush strokes in 3D. I’ve been working on Stroke-it for in my spare time for a while now and I’m excited to share it with you. At the heart of this experiment is my desire to help people create beautiful three-dimensional images that look and feel like genuine paint media. If, like me, you love looking at oil paintings close-up and seeing all those cool streaks and clumps the artist left there, I think you’ll have a great time with Stroke-it. But keep in mind, even though this is a digital technique, it still takes time and patience.

Stroke-it 1.5 UPDATE! I've rcenrtly added a new feature set called Autotrace to Stroke-it.  This makes it MUCH easier to trace over image files, or even image sequences.  For details on all this, please jump down the document to the section labeled Autotrace

I’m offering Stroke-it as both an asset and a learning tool. Please be aware that Stroke-it is not fool-proof.  There are ways to break it and it sometimes the results aren’t perfect. But they’re not really meant to be!

You are free to dive into the nodes of Stroke-it. See how it works, try your own ideas out, mess the whole thing up and start again, or even improve it! I’ve put lots of stickies in there to explain what various nodes and switches do. So it is possible to use it as a sort of tutorial. I learned a lot about procedural systems by building Stroke-it. If you’re like me and still learning this stuff, I think you should be able to get some knowledge from Stroke-it’s setup.

But please also remember that you’re buying the right to play with Stroke-it and make your own art. You must not pass the setup on to anyone else, even your buddy who’s just trying to learn, or sell it on as it is or altered. That wouldn’t be cool at all.

What you should do is share what you make! Anything you like. Good, bad, breathtaking, let’s see it. Stick it on Instagram with the #strokeit tag and let’s see what this thing can do with your crazy ideas. That’s what this is really about.

What is it? How does it work?

Stroke it works inside Houdini as a series of nodes stored in a subnet with logical controls for painting. It will work in any current version of Houdini. For now, it’s simply a .hip file. There’s no need to install an .hda or .otl.

It has two main modes, although you’re welcome to invent your own! First is simply to draw curves which become paint strokes. You can select colours in the Draw Curve node and Stroke it will automatically paint with them. You can also manually choose second and third colors to mix in to create the look of colors mixed on a palette.

Second is to sample colors from an input image. This is great for tracing over existing artwork like photographs. Stroke-it will read the colors off the points in your curves and select two colors to mix. You then have manual control over a third color and how much it is mixed in. Note: it’s also possible to import curves from other software, such as Adobe Illustrator. However, Houdini’s limited support for importing open curves can make this very difficult. The main issue is that Stroke-it works on simple open curves (like paths) which represent the centre of a stroke and curves imported from Illustrator will represent the outline of a stroke. It’s possible to convert them. But I’ve not found this to work very well.

A little more explanation.

The brush stroke works by creating a 3D object along a curve on the XZ plane (the floor, if you like). You can feed any sort of curves into it, but if you use the Draw Curve SOP, the stroke will read the pressure attribute from a tablet pen and this can be used to drive the stroke’s width.

The best way to use this is to create a Draw Curve SOP, set it to project onto the XZ plane, and draw several curves. Make sure the attributes are switched on.

Then feed this into a for-each connected piece loop with a metadata node. Pipe the main for-each node into the Brush Stroke SOPs first input and the meta-data into the second input. This will use the Iteration attribute in the metadata node to create a random seed which will randomly alter settings on each separate stroke and avoid repeating patterns in the strokes’ appearance.

In terms of color, the stroke has two modes. It can either read the color off the curves coming in or you can manually define the colors. The first option is best for tracing over images. In this case the curve takes is colors from the underlying image applied in the Attribute from
Map SOP to the incoming Grid SOP. You can select with points on the curve are used for these samples. Generally it’s a good idea to set Color01 to be sampled from the first point on the curve (point 0). You can then experiment and find the best point to sample for Color02. Color03 is always user defined.  This method will also read colors defined directly on the curves in the Draw Curve SOP. For this to work, disable any color attribute being transferred after the Draw Curve SOP.

If you wish to manually define your colors, tick the Override Input Colors checkbox. You can now set each color inside stroke it.

The mix between the three colors can be controlled manually as well. Color03 will generally only appear on the raised bristles in the stroke.  Colour03 is mainly intended as a way to simulate a dirty brush which has picked up some other color from the palette. But you can do whatever you want with it!

The remaining controls affect the physical appearance of the stroke.

Width is a master width control which runs along each stroke length. This is controlled first by a master value which defines the general scale of the width. Then using the ramp controls it’s possible to vary the width along the length of the stroke.

Length controls the strokes’ length and can of course be animated.

Dryness approximates the look of a drier brush by pushing parts of the stroke downwards. This will only work with a canvas object which obscures parts of the stroke which are below 0.0 in Y position. 

Overall height is a master control for how high the stroke is extruded upwards.

Use Bump just switches on a bump map in the RS Material which adds more fine detail to the bristle streaks.

Fix intersections eliminates unpleasant geometry intersections between strokes. This can be a computationally expensive process and it’s best to only switch this on after you’re happy with the look of your strokes.

Lockdown front edge is there to stop the leading edge lifting up off the canvas. It will force the front edge to stay at 0 in vertical position.

Bristle Count controls the number of thin grooves which run along the stroke. (It’s also tied to a bump map in the texture which amplifies this effect)

Bristle height controls how high the bristle grooves rise up.

Wobble Amount controls a horizontal distortion on the stroke to create a messy or jagged stroke look. Set it to 0.0 for a smooth stroke.

Wobble Frequency controls the scale of this displacement. Higher values create smaller details.

Leading Edge Height controls the height of the front edge of the stroke, where paint is still being pushed by the brush. This can create a sense of paint building up as the brush moves forwards.

Leading Edge Falloff controls the length of this buildup.

Leading Edge Distortion Amount breaks up the shape of the buildup

Leading Edge Dist Frequency controls the amount of detail in the leading edge distortion. Higher values produce smaller details.


Stroke-it now includes an Autotrace method.

This is made up of a geometry container called auto-trace, with several parameter controls for the auto-trace features, which contains the auto trace functions as well as a classic stroke-it node with controls for the look of the individual paint strokes.

A key difference with the auto-trace method is the geometry created is low resolution and the various bristle and distortion effects are largely achieved though render-time tessellation and displacement. This allows for many more strokes to be generated. 20K strokes is not unreasonable.

Auto trace works by analyzing an image and finding its various islands of color, such as a region of highlight on subject’s forehead. Each island is converted into a path representing the island’s boundary. These paths are then repeated within the island, like contours on a map, until the whole island is covered by paths. These paths are then fed into a stroke-it node to be converted into paint strokes.

Workflow.

Auto trace has three modes which are selected via a menu at the top of the parameters page: image setup, stroke setup and visualise stroke. Changing the mode will allow you to see various steps in the process, but will also increase bake time. Image setup bakes instantly, stroke setup should bake in less than 10 seconds, and visualise stroke can take anywhere from a few seconds to several minutes depending on the number of strokes you’re generating.

Start in image setup. Here you assign an image file to trace and adjust its crop and offset. It’s important to understand that the auto trace system bases all scale settings on the image file’s resolution. It’s best to keep this relatively low (around 2K maximum in either X or Y) unless you really need to pick out tiny details. This has no effect on the rendered image size. Because Stroke-it is completely procedural there is effectively no limit to the size of image you can render.

One effective way to work is to use one auto trace node to trace the whole image at a relatively low stroke density and then use another auto trace node to crop in to an area requiring higher stroke density (and thus the impression of higher resolution). The supplied version of Stroke-it comes with an example of this approach.

Once you’ve placed your image, switch the mode to stroke setup. You should see several curves in place of your image. By adjusting the stroke density, you can increase the number of strokes covering your image. A value of 100 is a good place to start, but values up to 800 will work. The stroke width setting works alongside the stroke density setting. The higher the stroke density, the lower the stroke width can be. A density of 100 should work well with a stroke width of 0.25. But this can vary depending on the resolution of your source image.

You will need to switch the mode to visualise stroke to see the width of your strokes and determine if the auto trace is covering enough of your image. (It’s likely that there will always be a few small holes when rendered. I fix these in Photoshop with Content Aware Fill.) This mode should give you a good idea of how the setup will look when rendered. You can experiment with different combinations of density and width. Just remember that it can take a while to bake a lot of strokes. So keep an eye on the density setting.

If you want to get additional control over the look of the actual strokes, you can dive into the auto trace node and find the Stroke-it node, which has all the Stroke-it settings such as wobble and wobble frequency. Just remember that this system uses low-res stokes which can’t hold quite as much detail as the full res strokes used in the other Stroke-it workflows.

Working in high-detail areas.

As I mentioned before you can mix different auto trace nodes to add extra detail to some areas. Simply copy and paste an auto trace node to duplicate it. (It May be wise to switch to image setup mode first). Use the crop factor to zoom in on an image section and the crop offset to move the crop to different parts of the image. Once you’ve chosen a region to focus on, just follow the previous set of steps.

One note on how this works. The crop function actually works as a zoom. Internally Stroke-it will rescale the cropped area to the same size as the full image. Then the strokes will be processed and applied. Finally the setup will scale the cropped section back to its original size. You won’t see any of this back-and-forth scaling. But this way of working allows you to keep the density/width proportions the same, even though you’re working on a smaller image.

Please refer to the Autotrace reference image included with Stroke-it to see how this works. 

Blobs

You'll also see a node called blobs.  This functions like a standard Stroke-it set and creates high-resolution paint strokes.  BUT, these can be based on stroked from an Autotrace node.  By default this will generate one blob stroke per every 100 Autotrace strokes.  You can adjust this by diving into the node and playing with the group range node.  Blobs are very handy for creating a layer of messy, heavy paint strokes on top of the Autotrace, to give that extra layer of realism.

