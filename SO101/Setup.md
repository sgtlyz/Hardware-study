# From the first print to a reviewed pick

Read [Lab.pdf](Lab.pdf) first. [Sources.md](Sources.md) pins the mechanical and software revisions. Work in a copy of the course. Use a local notebook for photos, trial logs and your own calibration. The [parts sheet](Parts.md) includes a fixed camera and the separate speed experiment.

## Follow one cube before buying parts

From the course root run `python -B SO101/rehearsal.py`. Add `--ask` to make the two paper permit decisions yourself. Use the same tabletop task throughout the course. Keep the before image, chosen pad, operator decision, first unexpected reading and independent outcome together.

The [offline rehearsal](rehearsal.py) passes nine synthetic color labels through station selection and the actual scheduler. A toy follower echoes the requested positions on a virtual clock. Both routes can return to rest with a red tray window. Predict the result before reading the separate, fictional film notes. Explain how the cube could still be on the rim.

Next, one reference patch is covered in a copy of the B scene. Compare the three scripted holds. Identify which occurred before a route was chosen, which lacked permission and which retained an out-of-range shoulder reading. The last log row records the stop time and reason. Keep the original observation even if its fields are invalid.

The rehearsal needs no hardware, image files or installed robot package. Its scripted permits, poses and film notes belong only to this exercise. The physical build still needs measured routes, geometric checks, a local operator interface and a supervised stop procedure.

## One-time computer setup

No install is needed for the introductory paper exercises. The offline course checks use Python 3.10 or newer. The pinned LeRobot source requires Python 3.12 or newer. Use a separate environment for the physical arm. For example, in Windows PowerShell with Git and Python 3.12 available, run the following from the SO101 directory. Verify compatibility and disk space before downloading LeRobot and the simulation assets.

    py -3.12 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    python -m pip install "lerobot[feetech] @ git+https://github.com/huggingface/lerobot.git@9f4476652dc4371618fcbe1607620e2e3b9e46a2" pillow
    python -m pip freeze > versions.txt
    lerobot-setup-motors --help
    lerobot-calibrate --help

On Linux or macOS use python3.12 and activate .venv/bin/activate with your shell. For photo review alone, only Pillow is needed beyond standard Python. Save the calibration ID and environment versions together. If the selected release changes commands, verify against the [official guide](https://huggingface.co/docs/lerobot/main/en/so101) and installed help before connecting.

## Hardware gates

1. Check the electrical ratings against the actual servo labels, cable orientation, adapter and supply. The reference uses six identical 7.4 V C001 motors and the upstream 5 V setup. Keep the separate 4.5 V speed experiment, bridge, supply and jumper harness disconnected. Assemble with the supervisor's risk assessment, a supported rest, a physical barrier and an accessible independent disconnect. Power loss can drop a link or release the payload. Keep everyone outside the possible sweep and fall zone.
2. Before assembly, label the adapter port using the official port-discovery procedure. Replace COM7 with the observed port and hs101 with a persistent unique ID. Run each command only at its own gate. Follow the setup prompt by name with just the requested loose motor connected. Isolate motor power for each cable change. Verify IDs before chaining. A preconfigured kit first needs an ID audit.

       lerobot-find-port
       lerobot-setup-motors --robot.type=so101_follower --robot.port=COM7

3. Follow the [official assembly diagrams](https://huggingface.co/docs/lerobot/main/en/so101) with the ID table in the lab. Clamp and guard the assembled arm. Before the supervised calibration follow the manufacturer's support and torque-off procedure. Do not force a powered joint. The driver can change torque state and write servo settings during connection. The calibration routine starts from the middle reference and records the joint ranges. Follow the wrist-specific prompt. Keep the printed calibration path and check that it belongs to this arm.

       lerobot-calibrate --robot.type=so101_follower --robot.port=COM7 --robot.id=hs101

4. Verify the direction, physical reference, usable interval and feedback of each axis with the supervisor before attempting a path. A calibration interval is wider than a collision-free operating interval. A newly loaded calibration, clamp shift, plug change or servo replacement invalidates old trials pending review. Stop on heat, noise, binding, unexpected motion or communications loss. Isolate power and inspect before deciding whether another trial is warranted.

## Model rehearsal

Use the complete [simulation directory](https://github.com/TheRobotStudio/SO-ARM100/tree/141aea7bcac2744d92998e30268c413202a56f96/Simulation/SO101) including assets for MuJoCo. A full checkout in a separate directory is the simplest way to preserve relative paths.

    git clone https://github.com/TheRobotStudio/SO-ARM100.git
    git -C SO-ARM100 checkout 141aea7bcac2744d92998e30268c413202a56f96
    python -m pip install mujoco
    python -m mujoco.viewer --mjcf=SO-ARM100/Simulation/SO101/scene.xml

Verify that the scene includes the new-calibration XML. Use joint names and model radians. For a quantitative check set the five named qpos entries in a separate MuJoCo script, call mj_forward, then inspect the gripper frame in base coordinates. Compare with model.py. Distinguish the tool frame from a jaw contact. Base collision meshes are missing upstream. Add your measured bench, base keep-out, tray, barriers and cable allowances before evaluating paths. Ensure every sample clears them. A screenshot of the final pose cannot establish the intervening sweep.

## Record a route locally

The exercise uses **two taught paths**, one to A and one to B, with the same tray, instead of online Cartesian servoing. The overhead camera selects the source. A route and the approved physical setup must match.

Use an approved low-speed teaching or jog interface under local supervision. Read the six positions at each stopped pose with the follower's get_observation method and its camera list empty. Do not hand-guide torque-enabled joints. Explicitly choose use_degrees=True. Log the arm, table, calibration, current route revision and measured open and gentle-grasp jaw settings. Never command a gripping position that relies on a hard stop. Stop if the fixture prevents a free path.

- Copy [Route.csv](Route.csv) separately for A and B. Fill low and high with the agreed **working** intervals for this installation. The first five columns are degrees. The last is the driver's 0–100 jaw scale. Mark the station and revision in the filename and external record.
- Fill all ten phases from an approved positioning session. Use the same arm pose at approach and grasp, then again at lower and release. Change only the jaw during each pair. Keep the planned jaw target constant while carrying. Reuse the exact supported rest target at park. Record actual readings separately from the agreed command values.
- Inspect the preview in simulation. A blank form produces a hold. The CSV loader takes its station and revision labels from you, so verify them against the signed physical record.

      python -B preview.py A-r1.csv A r1
      python -B preview.py B-r1.csv B r1

[The scheduler](cycle.py) interpolates joint coordinates with a nominal 50 ms period, at most 0.5° per arm step and one jaw unit per step. The eight extra samples at a phase boundary give 0.4 s of commanded dwell. These are teaching assumptions. Measure real lag, acceleration, tracking, grasp and stopping. If the local trials need a different schedule, revise the model and repeat the gate. A geometric path between valid endpoints can still be invalid.

## Integration contract for the operator

Keep the assistant on the [read-only review side](pick-review/SKILL.md). The course supplies the scheduler and a tested mock. You supply the locally commissioned paths, hardware supervision and site-specific stop handling. The following interface is for a supervised lab application only. None of the course command lines creates a robot, opens a port for a pick or turns on a motor.

| Input to run_once | Contract |
|---|---|
| robot | An already commissioned SO101Follower using degree mode, no camera streams on the bus call, correct arm ID, calibrated and stationary at supported rest. Verify is_calibrated and actual arm identity outside the scheduler. |
| record | A verified result from preview.load. Compare actual file and approval record independently. Never use the toy fixture on hardware. |
| station and revision | Manually confirmed tokens for the current image, measured path and fixture. Never pass a model response through automatically. |
| permit | Fresh local Boolean enable reading. Never substitute a constant or an AI decision. Physical isolation must work during a blocked call or process failure. |
| log | New empty list for requested, returned and measured positions. Save in a finally block, including the exception and incomplete attempt. |

The host should be reviewed with the lab supervisor. Require one explicit local confirmation, a current image, tested independent stop and cleared workspace. Check an empty dry run before carrying foam. At most one invocation per grant. Do not retry. On any exception execute the site's hardware stop procedure immediately. Stop dispatch alone cannot arrest a servo already tracking its last command. Support the links before disconnecting, since the driver normally releases torque. Preserve the log after reaching the safe state.

The scheduler checks the six keys, working intervals, phase order and returned command. The starting and final samples must be within one numerical unit and tracking within three per channel. Apply degrees to the arm and jaw-scale units to the jaw. Test or revise these bounds before use. A clipped command ends the trial. Feedback checks run between operations and cannot preempt a stalled driver. No software test here certifies a physical installation.

## Camera and result

Use a fixed camera. Export full before and after images with the identical crop, resolution and orientation. Preserve the continuous original witness. Use [lab page 5](Lab.pdf) for window positions, then run:

    python -B scene.py before.jpg
    python -B scene.py before.jpg after.jpg

To join the camera check to the two operator-measured files without sending motion, run the preview below. It selects the matching file only on a valid scene. Compare the printed proposal with the untouched camera frame and the signed station IDs. Check both files individually first. Never use a previous preview as a fresh grant.

    python -B station.py before.jpg A-r1.csv B-r1.csv r1

The red vote requires R at least 130 and at least 60 above both other channels. Inspect [the other thresholds](scene.py) and check them against a color sample in the room. Keep one lighting change out of tuning. A HOLD stops the attempt. A REVIEW suggests a station for the operator. CHECK_VIDEO requests an independent witness for a possible delivery. If registration, lighting, cube or route changes after the photograph, start a fresh review.

[Return to the course](README.md) · [Ten trials](Handoff.md)
