<p align="center">
        <img alt="logo" src="img/ava_final_design.gif" width=1000 />
    <h1 align="center">📱 Ava 📱</h1>
    <h3 align="center">Turning the Turing Test into a WhatsApp Agent</h3>
</p>

<p align="center">
    <img alt="logo" src="img/whatsapp_logo.png" width=100 />
</p>

## Table of Contents

- [Table of Contents](#table-of-contents)
- [Project Overview](#project-overview)
- [Features](#features)
- [Getting started](#getting-started)
- [How much is this going to cost me?](#how-much-is-this-going-to-cost-me)
- [The tech stack](#the-tech-stack)
- [License](#license)

## Project Overview

**Ava** is a WhatsApp agent that can engage with users in a realistic way, inspired by the film [Ex Machina](https://www.imdb.com/es-es/title/tt0470752/).

By the end of this project, Ava is capable of:

* Receiving and sending WhatsApp messages 📲
* Understanding your voice 🗣️
* Recognizing your images 🖼️
* Sending voice notes back 🎤
* Sharing updates about its "daily activities" 🚣
* Sending you images of its current activities 🖼️

<div style="text-align: center;">
    <video src="https://github.com/user-attachments/assets/6d1abefc-b4d8-4f66-9db6-a0e54b8df944" controls width="100%"></video>
</div>

---

## Features

* Build a fully working WhatsApp agent you can chat with on your phone
* LangGraph workflows for complex agent orchestration
* Long-term memory system using Qdrant as a Vector Database
* Groq models powering AI Agent responses
* STT pipeline using Whisper
* TTS pipeline using ElevenLabs
* High-quality image generation using FLUX diffusion models
* Image understanding using VLM models (llama-3.2-vision)
* Chat interface using Chainlit
* Deployable to Cloud Run
* Connected to the WhatsApp API

## Getting started

Before you begin, there are a few setup steps to complete — virtual environment creation, dependencies installation, `.env` file configuration, etc.

All of this is detailed here: [GETTING STARTED.md](docs/GETTING_STARTED.md).

> Make sure you follow the instructions in the doc before running the project.

---

## How much is this going to cost me?

The awesome thing about this project is **you can run it on your own computer for free!**

The **free tiers** from Groq, ElevenLabs, Qdrant Cloud, and Together AI are more than enough to get you going.

If you want to deploy to Google Cloud Run, you can get a free account and $300 in free credits. Even beyond that, Cloud Run is cheap — a buck or two for your experiments.

---

## The tech stack

<table>
  <tr>
    <th>Technology</th>
    <th>Description</th>
  </tr>
  <tr>
    <td><img src="img/groq_logo.png" width="100" alt="Groq Logo"/></td>
    <td>Powering the project with Llama 3.3, Llama 3.2 Vision, and Whisper. Groq models are awesome (and fast!!)</td>
  </tr>
  <tr>
    <td><img src="img/qdrant_logo.png" width="100" alt="Qdrant Logo"/></td>
    <td>Serving as the long-term database, enabling our agent to recall details you shared months ago.</td>
  </tr>
  <tr>
    <td><img src="img/cloud_run_logo.png" width="100" alt="Cloud Run Logo"/></td>
    <td>Deploying your containers easily to Google Cloud Platform</td>
  </tr>
  <tr>
    <td><img src="img/langgraph_logo.png" width="100" alt="LangGraph Logo"/></td>
    <td>Production-ready LangGraph workflows</td>
  </tr>
  <tr>
    <td><img src="img/elevenlabs_logo.png" width="100" alt="ElevenLabs Logo"/></td>
    <td>Amazing TTS models</td>
  </tr>
  <tr>
    <td><img src="img/together_logo.png" width="100" alt="Together AI Logo"/></td>
    <td>Behind Ava's image generation process</td>
  </tr>
</table>

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
