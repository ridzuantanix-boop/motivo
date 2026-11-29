# SuaraBM — default BM voiceover choice

Use this route when the user chooses SuaraBM or requests BM narration without an established voice preference. Offer alternatives without forcing a switch from an existing choice. This is a browser workflow, not a bundled API client.

User-supplied app link: [SuaraBM in Google AI Studio](https://aistudio.google.com/apps/6f395941-9fa4-42ea-bc5b-bb90fe0de6c7?showPreview=true). Automated web fetch could not inspect this app; voice names, controls, account access, quotas and export support must be checked in the actual browser. Do not invent an endpoint or claim the app has been tested.

1. Prepare `projects/<slug>/narration.txt` and a separate speaking-style note: Bahasa Melayu Malaysia, natural pacing, pronunciation and intended emotion. Keep stage directions out of spoken text. For drama, separate character lines; narration alone does not create lip-sync.
2. Open the supplied app in a visible browser using available browser tools. If Google sign-in, an account chooser or access permission is required, hand control to the user and ask them to sign in themselves. Never ask for their password, cookies or session tokens. Resume after access is available; do not keep retrying a login wall.
3. Inspect the actual controls. Let the user select from the voices/styles really available, or use the stated brief to propose a choice. With production authorization, enter the script and generate audio using the UI. Respect any shown quota/cost; selecting a provider during setup does not itself authorize generation.
4. Download/export using the app's available control. Save to `public/assets/<slug>/voiceover.<actual-extension>` and record provider, selected voice and style in project direction notes. Never rename MP3 bytes to WAV. If the agent cannot control the browser or download, give the user the link, ready-to-paste script and one next step; ask for the saved audio path.
5. Verify the file exists, inspect its format/duration with ffprobe, and listen when tools allow. Check pronunciation, clipping and pacing before timing the edit/captions to the actual audio. Report any listening limitation. Preserve original speaking-host audio for lip-sync.

No SuaraBM key belongs in MOTIVO's `.env` for this browser route. Google account login is separate from `GEMINI_API_KEY`. An inaccessible app is not a working connection: offer Google AI Studio manual, Google API or user audio and let the user choose; never silently substitute a voice provider.
