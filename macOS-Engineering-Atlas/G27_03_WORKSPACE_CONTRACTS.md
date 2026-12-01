# G27-03 — Workspace, notification and gesture contracts

Partial evidence, current macOS 27 family. No measured 26B131 behavior. See registry g27-03.* and component records. The state model below is an independent Linux candidate, not an Apple internal implementation.

## Shared interaction model

| Domain | Orthogonal state | Invariant |
|---|---|---|
| Notification | ID, app, arrival, banner, retained item, group, permitted actions | Dismiss banner is not implicitly clear history; stale actions cannot operate on replacement items |
| Widget | instance ID, provider, config, location, size, data revision, availability | Moving or resizing does not change identity; provider failure cannot block shell |
| Workspace | stable ID, display association, ordered projection, window membership, activation policy | Reordering does not change membership; deleting rehomes windows atomically |
| Stage Manager | enabled, group ID, group membership, recent-strip visibility, edge reveal | Stage group is not a workspace; toggling strip does not destroy groups |
| Overview | normal, all-window overview, app overview, show desktop, transition | Selection revalidates window identity, display and existence |
| Gesture | device, generation, fingers, owner, target, signed progress, completion | Cancelled or stale gesture never commits a workspace change |

Gesture lifecycle: idle → tracking → commit or cancel → settle → idle. Candidate progress is signed cumulative displacement divided by a configured travel distance; reversal subtracts displacement instead of starting another gesture. Clamp preview only, not cumulative displacement. Commit threshold is a configurable candidate, never a measured Mac value. A gesture with a changed finger count ends the previous lifetime; explicit new begin is required. A generation token prevents stale updates from affecting a later gesture. On display removal, screen lock or target removal, cancel without committing. Allow keyboard/mouse equivalents. Retargeting and animation settlement must preserve continuity; actual spring constants, velocity cutoff and easing are unknown.

On Wayland, a shell/compositor adapter owns global gesture routing; ordinary clients cannot assume global input access. Probe device capabilities. Do not infer a four-finger gesture on hardware without sufficient touch slots. No competing gesture daemon; do not derive tap-to-click from hold events. Bind scene changes to presentation feedback where supported and measure the input and presentation clocks separately.

## Visual capture and performance

Measure notification card size, stack offset, grouping gaps, action placement, reveal trajectory, banner lifetime by configured style; widget gallery and placement grid, material and focus variants; Spaces bar, overview thumbnail bounds, Stage Manager strip and edge hit zones; gesture displacement, frame intervals, latency and cancellation. Measure at 60/120 Hz where supported, light/dark, reduce motion/transparency, keyboard and RTL, one/two displays and normal/loaded GPU. Do not assign numeric Apple tokens without calibrated capture. Candidate implementation must use nonblocking provider updates, bounded preview cache and no persistent polling when idle.

## Reference fixtures — not executed

| ID | Action | Observation to record |
|---|---|---|
| G27W01 | Trigger temporary/persistent synthetic banners | Lifetime and retained item state |
| G27W02 | Group three notifications from two apps | Stack order and expansion; clear one vs all |
| G27W03 | Mute app; activate Focus; test authorized urgency | Presentation, sound and retention separately |
| G27W04 | Replace notification during action selection | Identity, action cancellation and race handling |
| G27W05 | Open Notification Center by date/time and edge gesture | Hit zone, animation, focus, dismissal |
| G27W06 | Place desktop/center widgets; reveal desktop | Host identity, placement, clipping and configuration |
| G27W07 | Provider offline, stale data, permission revoked | Placeholder, privacy and recovery |
| G27W08 | Assign app to workspace; switch activation preference | Routing vs membership |
| G27W09 | Delete/reorder workspace with windows | Rehome, focus and ordering |
| G27W10 | Enable Stage Manager; toggle recent strip | Prerequisite, group preservation and edge reveal |
| G27W11 | Competing left Dock and Stage Manager edge activation | Arbitration and cancellation |
| G27W12 | Enter overview using key and trackpad; close target mid-transition | Stale selection and focus recovery |
| G27W13 | Swipe then reverse before release; change finger count | Continuous progress, cancel, no duplicate action |
| G27W14 | Disconnect display or lock during gesture | Cancel and recover without losing windows |
| G27W15 | Repeat under load and accessibility variants | Frame traces, latency and usability |

Source audit: direct Apple notification guide and widget guide (first open succeeded; later widget reopen HTTP 429); indexed Stage Manager, Spaces, notifications settings and introductory guide; direct libinput 1.32.0 gesture manual and indexed event API. Three cited Apple direct attempts failed with HTTP 429. Earlier unrelated guide attempts also failed. Do not treat regional copies as independent evidence. All acceptance states OPEN.
