# DAVID PRIME — On-device model implementation plan

## Device target

Initial target: iPhone 14 Pro Max, iOS 18.x, 6 GB device RAM class. The available memory for an app is lower than total device RAM and changes with iOS pressure. Do not assume a 2B–4B model will be stable simply because its weight file fits in storage.

## Important platform boundary

The current DAVID PRIME deployment is a web app (PWA). A service worker, JavaScript, and browser storage do not provide access to Apple's Neural Engine or a native local inference runtime. A browser page cannot simply load a native Core ML model. True on-device generation therefore requires a native iOS host app or a separately installed local inference app that deliberately exposes a compatible local API.

Apple Foundation Models / Apple Intelligence is not the baseline for this device: Apple Intelligence-supported iPhones begin with iPhone 15 Pro / Pro Max, not iPhone 14 Pro Max.

## Candidate native runtime

Investigate CoreML-LLM (MIT-licensed runtime code) as the first native prototype because its published package documents iOS 18+ support and a Swift API. Its model catalog includes small candidates such as LFM2.5 350M and Qwen3.5 0.8B. Start with the smallest model and measure actual memory, thermal behavior, Persian quality, and token speed on the physical iPhone before considering larger weights.

Reference: https://github.com/john-rocky/CoreML-LLM

Do not treat benchmark figures from newer iPhones as performance promises for iPhone 14 Pro Max. Model weights have their own licenses; check each model's license before redistribution or commercial use.

## Planned architecture

- DAVID PRIME Core: chat UI, local memory, DAVID command language, settings, and conversation policy.
- ModelProvider interface: one request/response contract shared by all engines.
- RemoteGatewayProvider: current HTTPS Worker adapter.
- NativeLocalProvider: Swift adapter calling the on-device runtime; no API key and no network request for inference.
- MemoryStore: user-controlled local records, independent of whichever model is active.

The existing browser PWA remains useful for the interface and memory prototype. The native app must either own the same core logic or communicate with a clearly versioned local data format. Do not silently duplicate memories across unrelated app sandboxes.

## Build and installation constraints

A native iOS app must be compiled with Apple's toolchain. This repository can hold the Swift source and a macOS CI workflow, but CI compilation alone does not install an app on the user's iPhone. Device installation requires a valid signing/provisioning path (for example, an Apple development team and supported installation workflow). A free Apple ID does not remove all signing and refresh constraints.

The user currently has only an iPhone and no Mac. Therefore, do not claim the native offline engine is installed or running yet. First create and validate the native project in source control; then choose a realistic signing/install route before asking the user to download large model weights.

## Acceptance tests for the first local prototype

1. App launches in airplane mode after model download.
2. Model is loaded from app-managed local storage.
3. A short Persian prompt receives a coherent Persian response without network access.
4. Chat history and memories remain available after app restart.
5. The app handles low-memory termination gracefully and can unload the model.
6. No API key, chat text, or memory is sent to a remote service in local mode.

## What this does not promise

Local inference removes provider token quotas, but not hardware limits. It may be slower and less capable than a large hosted model. Model download size, RAM, battery use, heat, iOS background restrictions, and model licensing remain relevant.
