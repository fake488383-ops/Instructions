# Autonomous Completion & Voice Notification

## Purpose
This subsystem belongs inside Intelligent System. It closes a task only after the engineering, QA and Release Mode gates are supported by real evidence, then creates a local voice notification.

## Required completion sequence
1. All required Engineer work and domain self-verification are recorded.
2. QA Automation Engineer records PASS with actual automated-test evidence.
3. QA Testing Engineer records PASS after actually launching and manually checking the application.
4. The connected AI Agent builds the configured Release artifact and launches exactly one instance. It verifies the executable path, running process/PID, visible application window and single-instance state.
5. The AI Agent calls record_release_launch with the absolute executable path, PID, window_verified=true, single_instance_confirmed=true, and concise evidence. The MCP server independently checks that the file exists and, on Windows, that the supplied PID is running the same executable image.
6. generate_final_report may return PASS only when all previous gates pass and no correction remains unresolved.
7. Only after final PASS, call announce_completion. It uses built-in Windows System.Speech to create a task-specific WAV and attempts local playback. Duplicate calls do not replay or overwrite an existing notification.

## Spoken announcement
Task successfully completed. Development complete ho gayi hai. Testing pass ho gayi hai aur Release Mode successfully launch ho gaya hai.

## Speaker-off / muted behavior
Voice is synthesized into a WAV file before playback is attempted. If speakers are switched off, muted, disconnected, or unavailable, the WAV and notification record are still saved for later playback. Software cannot make sound audible through powered-off or disconnected speakers; the system must never claim that the user heard it. The notification result distinguishes file creation from playback attempt.

## Safety and truthfulness
- Never launch an arbitrary path. The connected AI Agent must use the project's configured/approved Release target and normal user permissions.
- Do not publish, deploy, elevate privileges, or change system audio settings as part of this local launch.
- Enforce one application instance; do not launch a second copy if one is already running.
- A process spawn alone is not a successful launch. Verify the visible application window.
- Any build, QA, process, window, or evidence failure means FAIL/BLOCKED and no success announcement.
- The voice notification is local/offline; no cloud voice service or internet connection is required.
- The machine must be awake and the Intelligent System MCP process running for immediate playback. If it is asleep/off, the saved WAV can be played after it wakes and the notification step is run.