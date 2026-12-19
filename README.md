# From an idea to an animated 3D model on the web

A project plan you can build on your own computer: create a picture with local AI, turn it into a 3D model, animate it in Blender with the help of an AI assistant, and show it on a web page.

![A blue 3D model on a web page with a pause button](demo.png)

**Status:** open project. The architecture is defined, and the Blender and web steps work. Ideas and questions are welcome in the Issues tab.

**What is here:** the step-by-step [plan](PLAN.md), a working Blender script and two web viewers to start from.

**My experience:** I have worked with every part of this pipeline: local AI for pictures and 3D models, animation in Blender through Claude Code, and a web platform of my own that shows 3D models in augmented reality. This plan puts the pieces together.

**Stack:** local image and 3D models, Blender, an AI assistant with MCP, Python, glTF Transform, Three.js

## The pipeline

```mermaid
flowchart LR
  T[Text] --> I[Local AI: picture]
  I --> M[Local AI: 3D model]
  M --> B[Blender: clean and animate]
  L[AI assistant] -- MCP --> B
  B --> C[Compress]
  C --> W[Three.js viewer]
```

| Step | What it does | Tools you can use |
|---|---|---|
| 1. Picture | Creates one object from a text | ComfyUI with the image model you prefer, or your own photo |
| 2. 3D model | Turns the picture into a shape with color | Hunyuan3D-2, InstantMesh, TripoSR or another one |
| 3. Cleaning | Reduces and centers the model | Blender |
| 4. Animation | Adds movement | Blender, with the AI assistant you like |
| 5. Web | Shows it to anyone with a link | glTF Transform and Three.js |

**You can change any tool.** From the 3D model on, every step reads and writes GLB, a format that holds the shape, the materials and the animation in one file.

The full plan, with a checklist for each phase, is in [PLAN.md](PLAN.md).

## Architecture decisions

| Decision | Why | What it costs |
|---|---|---|
| Separate steps connected by files | Each step can be repeated, replaced or tested alone | More files to keep in order |
| GLB between the 3D steps | Blender, browsers and game engines can read it | Some Blender effects don't fit in it |
| AI models on your own computer | Private, and no cost per model | Limited by the graphics card |
| One AI model in memory at a time | The picture and 3D models may not fit together | Loading each one takes time |
| The assistant connects through MCP | You can change the assistant and keep Blender as it is | It can run code, so it needs supervision |
| A person checks the result before the web step | Generated models often have errors on the back | It is not fully automatic |
| The web page only shows finished files | It needs no graphics server, so hosting is simple | Visitors can't create models there |

## How an AI assistant works inside Blender

**MCP** (Model Context Protocol) is a standard way to connect an AI assistant with other programs. It has two sides:

- **The assistant**, such as Claude or another one that supports MCP.
- **An MCP server for Blender**, which receives the requests and carries them out.

You write "make it turn once in 6 seconds" and see the change in Blender. Because MCP is a standard, you can change the assistant and keep the rest.

| | Assistant with MCP | A script such as `animate.py` |
|---|---|---|
| Good for | Exploring ideas, and changes for one model | Repeating the same steps on many models |
| Result | Can vary each time | The same every time |

They work well together: find the animation you like by talking with the assistant, then ask it to save the steps as a script.

## Try the last part now

The cleaning, animation and web steps already work with the files in this repository.

You need [Blender](https://www.blender.org/download/) and [Node.js](https://nodejs.org/). I tested it with Blender 5.3.

**1. Get a GLB file.** Use any model you have, or create one with the steps in [local-image-to-3d](https://github.com/FulkiDevOps/local-image-to-3d).

**2. Clean and animate it.** [animate.py](animate.py) reduces the triangles, centers the model, adds a looping turn and exports it. Blender runs without opening its window:

```bash
blender --background --python animate.py -- input.glb animated.glb 100000
```

The last number is the maximum number of triangles.

**3. Compress it for the web:**

```bash
npx @gltf-transform/cli optimize animated.glb model.glb --compress meshopt --texture-compress webp --simplify false --flatten false --join false
```

**4. See it in the browser.** [index.html](index.html) loads `model.glb` and plays every animation in it:

```bash
python -m http.server 8000
```

Then go to `http://localhost:8000`. The repository includes a small sample, so this step works right away.

## See it in augmented reality

[ar.html](ar.html) uses [model-viewer](https://modelviewer.dev/) to show the model and adds a button that places it in your room through the phone's camera.

- **Android:** opens the GLB file in Google's Scene Viewer, on phones that support ARCore.
- **iPhone:** uses Apple's Quick Look, which needs a USDZ file. Converting can lose the animation, so check the result.
- The phone needs to reach the page through HTTPS. A site published with GitHub Pages works; `localhost` on your computer doesn't.
- The page uses `model-ar.glb`, a copy without compression, because the phone's AR app may not read every format that a browser can.

## A real example

I ran the cleaning, animation and compression steps on a car that I had generated from one picture on my own computer:

| Step | Triangles | File size |
|---|---|---|
| Generated by the AI model | 892,532 | 27.3 MB |
| After Blender, with animation | 100,000 | 14.1 MB |
| After compression | 100,000 | 2.7 MB |

## Types of animation

| Type | What moves | Example |
|---|---|---|
| Object | The whole model | A product turning |
| Skeleton | Bones that bend the model | A person walking |
| Shape keys | Points of the surface | A face smiling |

The script adds the first type, which works with any model. A skeleton needs a rig, and generated models don't come with one: you add it in Blender.

## How Three.js plays it

```js
const gltf = await loader.loadAsync("model.glb");
const mixer = new THREE.AnimationMixer(gltf.scene);
for (const clip of gltf.animations) mixer.clipAction(clip).play();

// On every frame, move the animation forward by the time that passed
mixer.update(seconds);
```

Using the time that passed keeps the same speed on a fast computer and on a slow phone.

## What I have learned
- Reduce the triangles before adding a skeleton. Doing it later can damage how the model bends.
- Put the animation on a parent object, not on the mesh. You can then replace the model and keep the movement.
- Make the first and last frames match, or the loop jumps.
- Blender and Three.js use different axes for "up". The GLB export converts them, so don't rotate the model by hand.
- Offer a pause button, and respect people who ask their system for less movement.

## Learn more
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Google: Scene Viewer](https://developers.google.com/ar/develop/scene-viewer)
- [Blender: glTF export](https://docs.blender.org/manual/en/4.5/addons/import_export/scene_gltf2.html)
- [glTF Transform](https://gltf-transform.dev/cli)
- [Three.js: AnimationMixer](https://threejs.org/docs/pages/AnimationMixer.html)

---
These are general notes from my own experience. More about my work: [matias-pozzi.dev](https://matias-pozzi.dev)
