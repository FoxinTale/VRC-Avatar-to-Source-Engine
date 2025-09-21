# Jigglebones.
For setting up your own jigglebones, assuming you're starting from a VR chat avatar.  you'll need to look at the physbones on each part. 
Unfortunatley, the jigglebones do not function the same. As in, you put one on the nase and that's it. Unfortunatley you'll need to put one on every bone in the chain.
If your tail is 13 bones long, then that is 13 jigglebones. See the one on the fox moth for setting up a macro. (which works exactly the same as a function in regular programming)

Look at your physbone in Unity and note down everything except the colliders and their radius. Source just doesn't have those. 

Unfortunatley, there is a really painful part of this process that I have not yet found a better way. And that is the length. We have to calculate the distance between each bone on the chain in Unity.
Say our armature looks like so: TailRoot --> Tail.001 -->Tail.002 -/-> Tail.010. We have to find the distance between them. 
In Unity, you can go to the bone, on the right side in inspector. Click the three vertical dots, copy the position, and paste it somewhere. Do the same with the bone underneath it.

Now go to a 3d distance calculator to save you the trouble, and copy/paste the items into it (I may just make a program that can take a copy/paste into it and give you an output.)
Multiply the distance it gives you by ***52.4798***, and move the decimal to the right by at least one spot. This is your length for that one jigglebone. We have to do this for each damn chain.


== Pull.