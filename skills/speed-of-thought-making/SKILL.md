---
name: "speed-of-thought-making"
description: "Use this when someone throws out a creative or build idea (video, song, meme, post, prototype, tool) and wants it made fast: turns the idea into a verified, shippable piece in the fewest moves, with a quick preview first, objective checks, and a hard cap on polish rounds."
---
# Speed-of-thought making

Goal: idea in, verified thing out, as fast as the idea arrived. Speed comes from cutting wasted loops, not skipping checks.

## 0. Capture the idea in one line (seconds)
- Write: **what it is, who it's for, the feeling, where it ships**. Example: "60s anime dance video, our characters, joyful Eurodance, for socials."
- Infer everything else from context, memory and house style. Ask only if a wrong guess is expensive or irreversible. "Your call" / "surprise me" means decide and go.
- Say in one line what you're making, then start. Don't send a plan for approval.

## 1. Pick the smallest shippable form
- Smallest format that fully delivers the feeling: still > loop > short clip > full piece.
- Reuse before building: check the skill library, existing generators/scripts, prior assets, reference images. Extend a working script rather than writing a new one.
- Make everything original (own music, own characters). "Inspired by X" means capture X's emotion, tempo and energy, never its melody, lyrics, chords or footage.

## 2. Pick the method that won't fail twice
Known failure modes, choose around them up front:
- **AI video generation** drifts (hair, outfits, props), melts hands and can come out near-static. Fine for atmosphere and short shots. For dancing, hands, or characters that must stay on-model, use **rigged 2D cut-out / keyframed animation** or lock every shot to one fixed reference image.
- **Pure-oscillator synthesis** (numpy sines/saws) sounds like chiptune. Fine for chiptune or Eurodance/synth genres; for metal, rock, orchestral or acoustic use **real instrument samples/soundfonts** (fluidsynth + permissively licensed kits) or a commercially licensed track with credit.
- **Reused clip audio** leaks coughs, speech and laughter. Always strip the source audio and rebuild it.
- **Sign-ups from a cloud browser** are often blocked (face checks, silent code rejections). Prepare everything ready-to-post and let the human post from their phone instead of fighting the wall.

## 3. Preview in minutes, not hours
- Make one tiny proof first: one keyframe, one 4-6s low-res clip, or 8 bars of music. Check it before making the rest.
- Low-res and short until the approach is proven; full render only once.
- Run independent pieces in parallel (music while keyframes generate).

## 4. Verify objectively before showing anyone
Nobody on the team can see or hear by default, so measure:
- **Video**: send the file to a video reviewer with what it should contain and explicit yes/no questions (on-model? hands clean? motion real? stray text?). Pull a 1 fps contact sheet yourself.
- **Motion**: optical-flow or frame-diff score on the character region, discounting camera pan/zoom. Low score means a slideshow, not animation.
- **Audio**: run an AudioSet classifier (e.g. `MIT/ast-finetuned-audioset-10-10-0.4593`) in ~2s windows. Check the genre labels match, and Speech/Cough/Laughter/Throat clearing stay under 0.1. Also check loudness (about -14 LUFS) and true peak (about -1 dBTP).
- **Files**: ffprobe duration, resolution and fps; decode with no errors.
- Judge against the locked style target (the house look), not just the rules.

## 5. Two rounds, then change approach
- Round 1: fix what the checks found.
- Round 2: if the same kind of failure repeats, don't polish. **Switch method** (see step 2) and say so in one line.
- Never hand over something that failed its checks without saying exactly what's still wrong.

## 6. Ship it ready-to-use
- Deliver the file first, then one or two lines: what it is and any honest known flaw.
- For social: pre-make per-platform posts (caption, hashtags, 9:16 version when it's cheap, note that it's AI-assisted with original music). The human approves and posts.
- Save what you learned: log a 3-line lesson (what worked, what failed, what to do next time) where the team keeps lessons, and update this skill's failure list if a new failure mode showed up.

## Speed rules
- Decide fast on anything reversible; ask only about things that can't be undone, cost money, or go public.
- Finish one piece before starting the next.
- Progress updates only at real milestones: a preview is ready, a check failed, the approach changed, or it shipped.
- Keep compute lean: re-make only what failed, never the whole thing.
