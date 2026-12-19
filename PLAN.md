# Project plan: from an idea to an animated 3D model on the web

Follow it step by step, or give this file to your AI coding assistant as a starting point. Every tool is a suggestion: replace any of them with the one you prefer.

**Goal:** write a short description, get a 3D model made on your own computer, animate it by talking with an AI assistant, and show it on a web page.

**You need:** a computer with a graphics card that can run the AI models you choose, Blender, Node.js and Python.

## Phase 1: Create the picture

- [ ] Install a program that runs image models on your computer, such as ComfyUI.
- [ ] Choose an image model that fits your graphics card. Consider a quantized version if memory is short.
- [ ] Create a picture of **one whole object**, well lit, on a plain background, seen slightly from the side.
- [ ] Remove the background.

You can also skip this phase and use a photo you took.

**Done when:** you have a PNG with only the object.

## Phase 2: Turn the picture into a 3D model

- [ ] Choose an image-to-3D model. [local-image-to-3d](https://github.com/FulkiDevOps/local-image-to-3d) compares three.
- [ ] Generate the shape first. Add the texture when the shape looks right.
- [ ] Export it as GLB and look at it from every side.

**Done when:** the GLB opens in a viewer and the back of the object makes sense.

## Phase 3: Prepare it in Blender

- [ ] Import the GLB and keep a copy of the original.
- [ ] Reduce the triangles. Start with 100,000 and go lower if it still looks good.
- [ ] Center it on the floor and give it a sensible size.

**Done when:** the model is light, centered and still looks like the picture.

## Phase 4: Connect Blender with an AI assistant

- [ ] Choose an assistant that supports MCP. It can be Claude or any other you like, including a local model.
- [ ] Choose an MCP server for Blender, and follow its own instructions to install it.
- [ ] Test the connection with something small: "Add a cube and tell me its size".

**Use it with care:** these servers usually let the assistant run code inside Blender. Work on a copy and save before each change.

**Done when:** you ask for a change in words and see it happen in Blender.

## Phase 5: Animate it

- [ ] Choose the type: move the whole object, bend it with a skeleton, or change its shape.
- [ ] Ask for one change at a time and check each one.
- [ ] Make the first and last frames match, so the animation loops.
- [ ] When you like the result, ask the assistant to save the steps as a Python script.

Example requests:

> Make it float up and down gently, and complete one cycle in 4 seconds.

> Add a simple skeleton to the tail and make it move from side to side.

**Done when:** the animation plays in Blender and loops without a jump.

## Phase 6: Show it on the web

- [ ] Export a GLB with the animation included.
- [ ] Compress it. Aim for a few megabytes.
- [ ] Load it in a Three.js viewer and play the animation.
- [ ] Add a pause button and test it on an ordinary phone.
- [ ] Optional: add a button to see it in augmented reality.

**Done when:** someone else can open a link and see the model moving.

## Ideas to take it further

- One page where you write the description and wait for the finished model.
- A queue, so several people can use the same graphics card.
- A gallery of models that people can open and share.
- A library of animations to apply to any new model.
