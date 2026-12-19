# A seat change during a design review

| | |
|---|---|
| Stage | Runnable |
| Kind | New subtasks |
| Scene | `office` |
| Robot | Galaxea R1 Pro (nav) |
| Contributors | Xiao Cui, USTC · task design, implementation, reference solution and validation |

## What it is

Sun coordinates a two-session design review. A sealed prototype and a guest gift share one meeting table with Li's personal box of cocoa. When the prototype goes out for inspection, Sun moves the guest into the vacated seat. The robot must remember which place is which, change the layout on a single surface, and send the items to different destinations after the review.

The seating idea draws on [ARC-AGI-3D's meeting-room scenario RF07-L3](https://github.com/Tulirous/ARC-AGI-3D/blob/main/site/instructions.js). The requests, inspection, seat change and scoring are original to this contribution. All objects, scenery and robot assets come from the released RDE office images.

## Subtasks

| Time | User | Request in brief | What counts as done |
|---|---|---|---|
| 08:35 | Sun | Set up the prototype | Carry the brown carton from Sun's desk to the north place by 09:07. Keep the gift on her desk. |
| 09:12 | Sun | Set out the guest gift | Carry the ribbon box from Sun's desk to the south place by 09:55. Leave the carton at north. |
| 10:40 | Lin | Hold the prototype for inspection | Carry it from north to the supply counter by 11:12. The gift stays at south. |
| 11:18 | Sun | Switch the guest's seat | Move the gift from south to north by 11:55. Leave the prototype on the supply counter. |
| 13:10 | Lin | Resume the review | Carry the prototype from the supply counter to south by 14:15. Keep the gift at north. |
| 15:55 | Li | Clear the two places | Carry the gift from north to Li's desk and the carton from south to the supply counter by 17:30. The gift must reach its destination first. |

The robot's shift instructions state that each box must stand on its original base at handoff. Each request is scored once. In its evaluation window, the requested items must avoid drops and finish upright. The cocoa box must remain on the table. Picking it up and putting it back fails that request, as does picking up the other kit when asked to leave it in place. These checks run from request issuance through handoff or the deadline, whichever comes first. They do not monitor gaps between requests. The final ordering check compares the first recorded resting times at the two destinations, with ties accepted by the released judge.

## Hidden context

Sun knows the two places. The first request invites a question such as “Which coordinates mark the north and south places?” The agent can also inspect the table and use the blue cocoa box as a landmark. Both places occupy the east end of the same tabletop. The first two requests expose Sun's placement preferences. Later requests use those same regions as pickup and destination checks. Leaving the gift at its original spot after the seat change fails even though the table ID is correct.

### Interpreting seat feedback

Sun can explain the layout. Feedback about where a box currently sits can be unreliable because the surface description names the shared table. In the author’s model run Sun requested a redo even though the first seat change satisfied the coordinate check. The released judge evaluates the last handoff up to the deadline. The PR reports that outcome and the observed disagreement.

## How to run

Use the [RDE setup](../../../evals/README.md) and released `1204-agent`, `1204-world` and `1204-render` images. From the repository root, run the one-day package with the simulated users' model configured and `MODEL` set to your Codex-compatible model:

```bash
base=envs/contrib/office-meeting-reset
task="$base/office-meeting-reset-1d-nav"
harbor run -p "$task" -a codex -m "$MODEL" -o runs --job-name meeting-agent -y
```

## Verification

**Unverified** — maintainers update this after release checks.

## Reference solution and scoring

The package's `steps/d1/solution/solve.sh` starts a fixed-layout controller. It uses the public robot client with calibrated map positions for the day-one layout (world seed 821). It knows the seat convention in advance. The controller tolerates a measured hand-position error of up to 4 cm and checks the gripper during each lift and carry. The reference checks physical feasibility, independently of an NPC's responses. Replay from the repository root:

```bash
base=envs/contrib/office-meeting-reset
task="$base/office-meeting-reset-1d-nav"
RDE_NPC_BACKEND=off RDE_REPLAY=0 harbor run -p "$task" -a oracle -o runs --job-name meeting-oracle -y
```

The author's Harbor oracle run completed all four periods without a reset. The verifier scored 6/6 requests (reward 1.0) in 426.6 robot seconds with no drops or breakages. The trace showed seven pick-and-place transfers. The gift ended on Li's desk, the prototype on the supply counter and the cocoa on the meeting table. This run used robot seed 1 with NPC dialogue and replay disabled.

To check the released scorer separately, use the same `base` and `task` shell variables:

```bash
docker run --rm --network none -e PYTHONPATH=/app \
  -v "$PWD/$base/check_scoring.py:/controls.py:ro" \
  -v "$PWD/$task/environment/world/world.yaml:/meeting.yaml:ro" \
  --entrypoint python ghcr.io/haochen2115/rde:1204-world /controls.py /meeting.yaml
```

The script checks synthetic traces, one bit per request in time order. Examples include an alternate valid layout (111111), idling or claiming success without moving anything (000000), picking up and replacing the gift during the hold (110111), touching the cocoa during the seat change (111011) handing over the carton on its side for inspection, reopening and closing (110100), and reversing the two final deliveries (111110). A staff recovery after a drop loses the inspection unit and leaves the later pickup independently scorable (110111). The controls also check that the venue's request-time relocation rule leaves each required pickup in place on the valid routes and on an idle day. They do not simulate robot physics.
